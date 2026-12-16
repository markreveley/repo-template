#!/usr/bin/env python3
"""check_test_links.py [repo]: follow the ID labels that link a scenario in openspec/specs/ to the test that checks it (README, R48).

What it reports is in openspec/specs/test-links/spec.md. It can't tell whether a test really checks the scenario it cites.
Exit 0 prints "test links ok"; exit 1 means at least one finding; exit 2 means the directory does not exist.
Standard library only; Python 3.9 or later.
"""
import os
import re
import subprocess
import sys

LABEL = r"[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*-\d+(?:\.\d+)*"
HEADING = re.compile(rf"^(?:### Requirement|#### (Scenario)):\s*(?:\[({LABEL})\])?\s*(.*)$")
TEST_LINE = re.compile(r"^- \*\*Test:\*\*\s*(.*)$")
CITATION = re.compile(rf"\[({LABEL})\]")
SKIP_DIRS = {".git", "node_modules", "deps", "_build", "vendor", "target", ".venv", "__pycache__"}
TOO_BIG = 1_000_000


def read(p):
    try:
        if os.path.getsize(p) > TOO_BIG:
            return ""
        with open(p, encoding="utf-8", errors="ignore") as f:
            return f.read()
    except OSError:
        return ""


def prefix(label):
    return label.rsplit("-", 1)[0]


def headings(r, rel):
    """Each requirement and scenario in a spec: its place, label (or None), name, whether it is a scenario, and the files its Test line names."""
    found, fence = [], False
    for n, line in enumerate(read(os.path.join(r, rel)).split("\n"), 1):
        if line.lstrip().startswith("```"):
            fence = not fence
        if fence:
            continue
        m = HEADING.match(line)
        if m:
            found.append({"at": f"{rel}:{n}", "label": m.group(2), "name": m.group(3).strip(), "scenario": bool(m.group(1)), "files": []})
        m = TEST_LINE.match(line)
        if m and found:
            found[-1]["files"] = [f.split(":")[0] for f in re.findall(r"`([^`]+)`", m.group(1))]
    return found


def spec_files(r, *under):
    out = []
    for dirpath, dirs, files in os.walk(os.path.join(r, "openspec", *under)):
        if under == ("changes",) and dirpath.endswith(os.path.join("openspec", "changes")):
            dirs[:] = [d for d in dirs if d != "archive"]
        out += [os.path.relpath(os.path.join(dirpath, f), r) for f in files if f == "spec.md"]
    return sorted(out)


def code_files(r):
    """Every file that could cite a label: what git tracks or would track; outside a git repo, every file not in SKIP_DIRS."""
    files = None
    try:
        top = subprocess.run(["git", "-C", r, "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
        if top == os.path.realpath(r):
            files = subprocess.run(["git", "-C", r, "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                                   capture_output=True, text=True, check=True).stdout.split("\0")
    except (OSError, subprocess.CalledProcessError):
        pass
    if files is None:
        files = []
        for dirpath, dirs, names in os.walk(r):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            files += [os.path.relpath(os.path.join(dirpath, f), r) for f in names]
    return sorted({f for f in files if f and not f.endswith(".md") and not f.startswith("openspec" + os.sep)})


def unlabelled(rel, items):
    """Each scenario with no ID label; a spec where none has one is a single finding."""
    scenarios = [h for h in items if h["scenario"]]
    bare = [h for h in scenarios if not h["label"]]
    if bare and len(bare) == len(scenarios):
        return [f"{rel}: none of its {len(bare)} scenario(s) has an ID label, such as [AUTH-3.1] (R48)"]
    return [f"{h['at']}: scenario '{h['name']}' has no ID label (R48)" for h in bare]


def findings(r):
    out, seen = [], {}
    for rel in spec_files(r, "specs"):
        items = headings(r, rel)
        out += unlabelled(rel, items)
        for h in items:
            label = h["label"]
            if not label:
                continue
            if label in seen:
                out.append(f"{h['at']}: the label [{label}] is already used at {seen[label]} (R48)")
                continue
            seen[label] = h["at"]
            for f in h["files"]:  # a file that does not exist is the layout check's finding (R43)
                p = os.path.join(r, f)
                if os.path.isfile(p) and label not in CITATION.findall(read(p)):
                    out.append(f"{h['at']}: {f} does not cite [{label}] '{h['name']}'; put the label in a comment at the test that checks it (R48)")
    changes = {rel: headings(r, rel) for rel in spec_files(r, "changes")}
    for rel, items in changes.items():
        out += unlabelled(rel, items)
    known = set(seen) | {h["label"] for items in changes.values() for h in items if h["label"]}
    if not known:
        return out
    prefixes = {prefix(label) for label in known}
    for f in code_files(r):
        for n, line in enumerate(read(os.path.join(r, f)).split("\n"), 1):
            for label in CITATION.findall(line):
                if label not in known and prefix(label) in prefixes:
                    out.append(f"{f}:{n}: cites [{label}], which no spec has (R48)")
    return out


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    root = argv[0] if argv else "."
    if not os.path.isdir(root):
        print("no such directory: " + root, file=sys.stderr)
        return 2
    found = findings(root)
    for f in found:
        print(f)
    print(f"{len(found)} finding(s)" if found else "test links ok")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
