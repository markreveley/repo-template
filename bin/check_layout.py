#!/usr/bin/env python3
"""check_layout.py [repo] | --list-checks: report where a client repo departs from repo-template (README, "What the check enforces").

Reads file and folder names, CLAUDE.md's import, the R3 exceptions and the archive repo named in AGENTS.md (or LOCAL.md), the folder READMEs' links,
the sync record, the dates and session ids in state.md and AGENTS.md, the section headings and decision lines of ARCHITECTURE.md,
the links in tracked Markdown files, and the Purpose and Test lines of the specs in openspec/, when there is one; nothing else.
check_test_links.py also reads the repo's other files for the labels they cite.
Exit 0 prints "layout ok"; exit 1 means at least one finding; exit 2 means the directory does not exist.
Standard library only; Python 3.9 or later.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import check_test_links  # noqa: E402
import client_sync  # noqa: E402

FOLDERS = client_sync.DEFAULT_FOLDERS
GOVERNING = client_sync.GOVERNING
ROOT_ALLOWED = {"README.md", "AGENTS.md", "CLAUDE.md", "state.md", "LOCAL.md", "LICENSE.md", "CHANGELOG.md"}
NEXT_FILES = ("next.md", "next-agents.md", "next-operator.md")  # where a repo kept its next steps before R30 moved them out of it


def read(p):
    try:
        with open(p) as f:
            return f.read()
    except OSError:
        return ""


def root_files(r):
    return [f"missing at root: {f}" for f in ("README.md", "AGENTS.md", "CLAUDE.md") if not os.path.isfile(os.path.join(r, f))]


def state_file(r):
    if os.path.isfile(os.path.join(r, "state.md")):
        return []
    for f in ("AGENTS.md", "next.md"):
        if re.search(r"^## State\b", read(os.path.join(r, f)), re.M):
            return [f"missing at root: state.md (move the State and Environment facts in {f} into it, from template/state.md; R30)"]
    return ["missing at root: state.md (start it from template/state.md)"]


def no_next_file(r):
    """One finding for the repo, however many of the files are left and whatever they hold."""
    left = [f for f in NEXT_FILES if os.path.isfile(os.path.join(r, f))]
    if not left:
        return []
    return [f"next steps still kept at the root: {', '.join(left)} (move each step onto the matter it serves or into an issue in md/issues/, "
            f"drop the ones that are done, then delete the file{'s' if len(left) > 1 else ''}; R30)"]


EXCEPTIONS = re.compile(r"^## Exceptions to repo-template\s*$(.*?)(?=^## |\Z)", re.M | re.S)


def exceptions(r, rule):
    """The names in backticks on the bullets of AGENTS.md's exceptions section that open with the given rule (R38)."""
    names = set()
    for line in "\n".join(m.group(1) for m in EXCEPTIONS.finditer(read(os.path.join(r, "AGENTS.md")))).split("\n"):
        if re.match(rf"^- \*{{0,2}}{rule}\b", line):
            names.update(re.findall(r"`([^`/]+)`", line))
    return names


ARCHIVE_LINE = re.compile(r"^- Archive repo: (`[\w.-]+/[\w.-]+`|named in `LOCAL\.md`)", re.M)
ARCHIVE_NAME = re.compile(r"^-? ?Archive repo: `([\w.-]+)/([\w.-]+)`(.*)$", re.M)


def archive_named(r):
    if ARCHIVE_LINE.search(read(os.path.join(r, "AGENTS.md"))):
        return []
    return ["AGENTS.md does not name the repo's archive repo: add \"- Archive repo: `<owner>/<repo>`.\" "
            "to its Working section, or \"- Archive repo: named in `LOCAL.md`.\" in a public repo (R39)"]


def archive_repo(r):
    """(owner, repo) of the repo's archive repo, from AGENTS.md, or from LOCAL.md when AGENTS.md says it is named there (R39).
    None when it is not named, cannot be read on this machine, or is the repo itself."""
    for f in ("AGENTS.md", "LOCAL.md"):
        m = ARCHIVE_NAME.search(read(os.path.join(r, f)))
        if m:
            return None if "(this repo)" in m.group(3) else (m.group(1), m.group(2))
    return None


SKIP_DIRS = {".git", "node_modules", "deps", "_build", "vendor", "target", ".venv", "__pycache__"}


def tracked_markdown(r):
    """The repo's tracked .md files, from git; in a directory that is not a git repo, every .md file outside SKIP_DIRS."""
    try:
        out = subprocess.run(["git", "-C", r, "ls-files", "-z", "--", "*.md"], capture_output=True, text=True, check=True).stdout
        if subprocess.run(["git", "-C", r, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() == os.path.realpath(r):
            return sorted(f for f in out.split("\0") if f)
    except (OSError, subprocess.CalledProcessError):
        pass
    found = []
    for dirpath, dirs, files in os.walk(r):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        found += [os.path.relpath(os.path.join(dirpath, f), r) for f in files if f.endswith(".md")]
    return sorted(found)


def no_archive_links(r):
    archive = archive_repo(r)
    if not archive:
        return []
    owner, repo = (re.escape(x) for x in archive)
    url = re.compile(rf"github\.com/{owner}/{repo}(?![\w.-])|{owner}\.github\.io/{repo}(?![\w.-])", re.I)
    out = []
    for f in tracked_markdown(r):
        if f == "LOCAL.md":
            continue
        for n, line in enumerate(read(os.path.join(r, f)).split("\n"), 1):
            if url.search(line):
                out.append(f"{f}:{n}: links into the archive repo; remove the link, and keep what it attributed in the archive repo's "
                           f"list for this repo, naming the target at most in words (R40, R41)")
    return out


def loose_root(r):
    allowed = ROOT_ALLOWED | set(NEXT_FILES) | exceptions(r, "R3")  # a next-step file is no_next_file's finding, not a second one here
    return [f"loose document at root: {f} (a governing document goes in md/governance/, anything else under md/; "
            f"or list it in AGENTS.md as an exception to R3, R38)"
            for f in sorted(os.listdir(r)) if f.endswith(".md") and f not in allowed and os.path.isfile(os.path.join(r, f))]


def claude_import(r):
    p = os.path.join(r, "CLAUDE.md")
    if os.path.isfile(p) and not re.search(r"^@AGENTS\.md", read(p), re.M):
        return ["CLAUDE.md does not import AGENTS.md (expected a line '@AGENTS.md')"]
    return []


def md_folders(r):
    if not os.path.isdir(os.path.join(r, "md")):
        return ["no md/ folder"]
    return [f"missing default folder: md/{d}/" for d in FOLDERS if not os.path.isdir(os.path.join(r, "md", d))]


def no_analysis(r):
    if os.path.isdir(os.path.join(r, "md", client_sync.MOVED_OUT)):
        return [f"md/{client_sync.MOVED_OUT}/ exists: analyses live in the archive repo; move each one there, then run /client-sync --migrate (R34)"]
    return []


def md_readmes(r):
    md = os.path.join(r, "md")
    if not os.path.isdir(md):
        return []
    return [f"no README in md/{d}/" for d in sorted(os.listdir(md))
            if os.path.isdir(os.path.join(md, d)) and not os.path.isfile(os.path.join(md, d, "README.md"))]


def readme_links(r):
    out = []
    for folder in [""] + FOLDERS:
        p = os.path.join(r, "md", folder, "README.md")
        rel = folder + "/" if folder else ""
        if os.path.isfile(p) and f"template/md/{rel}README.md" not in read(p):
            out.append(f"md/{rel}README.md does not link to its rules (template/md/{rel}README.md in repo-template; R7)")
    return out


def loose_md(r):
    md = os.path.join(r, "md")
    if not os.path.isdir(md):
        return []
    return [f"loose document in md/: md/{f} (it belongs in one of md/'s folders)"
            for f in sorted(os.listdir(md)) if f.endswith(".md") and f != "README.md" and os.path.isfile(os.path.join(md, f))]


def governance_only(r):
    g = os.path.join(r, "md", "governance")
    if not os.path.isdir(g):
        return []
    ok = {"README.md"} | {n + ".md" for n in GOVERNING}
    return [f"unexpected file in md/governance/: {f}" for f in sorted(os.listdir(g)) if f not in ok]


def leftover_pins(r):
    out = []
    for dirpath, _, files in os.walk(os.path.join(r, "md")):
        for f in files:
            p = os.path.join(dirpath, f)
            if f.endswith(".md") and re.search(r"^<!-- pinned from repo-template", read(p), re.M):
                out.append(f"pinned template block left in {os.path.relpath(p, r)} (run /client-sync --migrate; R7)")
    return out


# A date or a session id in the handoff or the rules is nearly always history. Dates inside a path or a file name
# (md/plans/2026-11-23-x/) are references, not history, so a date touching "/", "-" or a word character is skipped.
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
DATED = re.compile(rf"(?<![\w/-])20\d\d-\d\d-\d\d(?![\w/-])|\b(?:{MONTHS}) \d{{1,2}}\b|session_[0-9A-Za-z]{{8,}}|claude\.ai/chat/[0-9a-f-]{{8,}}")
DATED_OK = "<!-- dated -->"


def dated_lines(r):
    out = []
    for f in ("state.md", "AGENTS.md"):
        lines = read(os.path.join(r, f)).split("\n")
        front = lines[0] == "---"
        fence = False
        for n, line in enumerate(lines, 1):
            if front:
                front = not (n > 1 and line == "---")
                continue
            if line.lstrip().startswith("```"):
                fence = not fence
                continue
            if fence or DATED_OK in line:
                continue
            m = DATED.search(line)
            if m:
                out.append(f"{f}:{n}: '{m.group(0)}' looks like history; write what is true now, and leave when it happened to git "
                           f"(a date the reader needs, such as a deadline: end the line with {DATED_OK}; R20, R30, R32)")
    return out


BUILD_FILES = ("mix.exs", "package.json", "pyproject.toml", "setup.py", "Cargo.toml", "go.mod", "lakefile.lean", "lakefile.toml",
               "Gemfile", "pom.xml", "build.gradle", "build.gradle.kts", "CMakeLists.txt")
NOT_SOURCE = {"md", "deps", "_build", "node_modules", "vendor", "target", "template"}
ARCHITECTURE = os.path.join("md", "governance", "ARCHITECTURE.md")
SECTION = re.compile(r"^## (\d)\.\s", re.M)
DECISION = re.compile(r"^### (D\d+)\.")
STATUS_LINE = re.compile(r"^\*(proposed|accepted|built) · \d{4}-\d{2}-\d{2}\*$")
SUPERSEDED_LINE = re.compile(r"^\*superseded\b")
OLD_STATUS_LINE = re.compile(r"^\*(proposed|accepted|built|superseded by D\d+) · \d{4}-\d{2}-\d{2} · analysis: ")


def build_files(r):
    found = [f for f in BUILD_FILES if os.path.isfile(os.path.join(r, f))]
    for d in sorted(os.listdir(r)):
        if d.startswith(".") or d in NOT_SOURCE or not os.path.isdir(os.path.join(r, d)):
            continue
        found += [f"{d}/{f}" for f in BUILD_FILES if os.path.isfile(os.path.join(r, d, f))]
    return found


def architecture_present(r):
    found = build_files(r)
    if found and not os.path.isfile(os.path.join(r, ARCHITECTURE)):
        return [f"no {ARCHITECTURE}, and the repo builds code ({found[0]}): write it from template/md/governance/ARCHITECTURE.md (R37)"]
    return []


def architecture_form(r):
    text = read(os.path.join(r, ARCHITECTURE))
    if not text:
        return []
    out = []
    numbers = [int(n) for n in SECTION.findall(text)]
    if numbers[:5] != [1, 2, 3, 4, 5]:
        out.append(f"{ARCHITECTURE}: its sections are not '## 1.' to '## 5.' in order (R10)")
    elif build_files(r):
        parts = SECTION.split(text)
        for n, body in zip(parts[1::2], parts[2::2]):
            if int(n) <= 4 and not [l for l in body.splitlines()[1:] if l.strip() and not l.startswith("#")]:
                out.append(f"{ARCHITECTURE}: section {n} is empty, and the repo builds code (R37)")
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = DECISION.match(line)
        if not m:
            continue
        nxt = next((l.strip() for l in lines[i + 1:] if l.strip()), "")
        if SUPERSEDED_LINE.match(nxt):
            out.append(f"{ARCHITECTURE}: {m.group(1)} is marked superseded; delete it, since the file holds only the decisions in force and git has the rest (R35)")
        elif OLD_STATUS_LINE.match(nxt):
            out.append(f"{ARCHITECTURE}: {m.group(1)}'s status line still carries analysis, thread and claims; cut it to "
                       f"'*<status> · YYYY-MM-DD*' once the archive repo lists them (R35, R41)")
        elif not STATUS_LINE.match(nxt):
            out.append(f"{ARCHITECTURE}: {m.group(1)} does not open with its status line, '*<status> · YYYY-MM-DD*' (R35)")
    return out


OPENSPEC = "openspec"
SCENARIO = re.compile(r"^#### Scenario:\s*(.*)$")
TEST_LINE = re.compile(r"^- \*\*Test:\*\*\s*(.*)$")


def openspec_layout(r):
    if not os.path.isdir(os.path.join(r, OPENSPEC)):
        return []
    return [f"{OPENSPEC}/ has no {p} (set it up as template/openspec/README.md says; R42)"
            for p in ("config.yaml", "specs", "changes") if not os.path.exists(os.path.join(r, OPENSPEC, p))]


def spec_form(r):
    """Each spec has a Purpose with text, and each scenario a Test line naming files that exist, or none (R43).
    Reads openspec/specs/ only: a change still being written may not have its tests yet."""
    specs = os.path.join(r, OPENSPEC, "specs")
    if not os.path.isdir(specs):
        return []
    out = []
    for cap in sorted(os.listdir(specs)):
        rel = f"{OPENSPEC}/specs/{cap}/spec.md"
        if not os.path.isfile(os.path.join(r, rel)):
            continue
        text = read(os.path.join(r, rel))
        purpose = re.search(r"^## Purpose[ \t]*$(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not purpose or not purpose.group(1).strip():
            out.append(f"{rel}: no Purpose saying why the capability exists (R43)")
        scenario = None  # (line number, name) of a scenario whose Test line has not been seen
        for n, line in enumerate(text.split("\n") + ["#"], 1):
            if scenario and re.match(r"^#{1,4}(\s|$)", line):
                out.append(f"{rel}:{scenario[0]}: scenario '{scenario[1]}' has no '- **Test:**' line (name the file that checks it, or none; R43)")
                scenario = None
            m = SCENARIO.match(line)
            if m:
                scenario = (n, m.group(1).strip())
            m = TEST_LINE.match(line)
            if m:
                scenario = None
                files = [f.split(":")[0] for f in re.findall(r"`([^`]+)`", m.group(1))]
                if not files and m.group(1).strip().rstrip(".") != "none":
                    out.append(f"{rel}:{n}: the Test line names no file in backticks, and does not say none (R43)")
                out += [f"{rel}:{n}: the Test line names {f}, which does not exist (R43)" for f in files if not os.path.exists(os.path.join(r, f))]
    return out


def sync_record(r):
    if not client_sync.synced_commit(r):
        return [f"no sync record: {client_sync.SYNC_FILE} with a 'synced: <commit>' line (run /client-sync --init; R31)"]
    return []


def sync_current(r):
    if os.path.realpath(r) == client_sync.HERE:
        return []
    c = client_sync.synced_commit(r)
    if not c:
        return []
    try:
        files = client_sync.changed_since(c)
    except RuntimeError:
        return [f"repo-template has no commit {c[:7]}; fetch its full history, or the record is wrong (R31)"]
    return [f"repo-template changed since this repo's last sync ({len(files)} file(s)); run /client-sync (R31)"] if files else []


# (description for the README table, rule, function). The README's table is --list-checks; a test keeps them equal.
CHECKS = [
    ("`README.md`, `AGENTS.md` and `CLAUDE.md` exist at the root", "R1", root_files),
    ("`state.md` exists at the root; a repo still keeping State in `AGENTS.md` or `next.md` is told to move it", "R1, R30", state_file),
    ("No `next.md`, `next-agents.md` or `next-operator.md` is at the root; what is left of them is one finding, which says where the steps go", "R30", no_next_file),
    ("No other `.md` file sits at the root, except `LOCAL.md`, `LICENSE.md`, `CHANGELOG.md` and those `AGENTS.md` lists as exceptions to R3", "R3, R38", loose_root),
    ("`CLAUDE.md` has a line starting `@AGENTS.md`", "R4", claude_import),
    ("`AGENTS.md` names the repo's archive repo, or says it is named in `LOCAL.md`", "R39", archive_named),
    ("No tracked `.md` file links into the archive repo `AGENTS.md` names (or `LOCAL.md`, when `AGENTS.md` says it is named there), unless the repo is its own archive", "R40", no_archive_links),
    ("`md/` exists, and so do its six default folders", "R5", md_folders),
    ("`md/` has no `analysis/` folder", "R34", no_analysis),
    ("Every folder directly in `md/` has a `README.md`", "R6", md_readmes),
    ("`md/README.md` and each default folder's README link to repo-template's rules for that folder", "R7", readme_links),
    ("No `.md` file sits directly in `md/` except `md/README.md`", "R9", loose_md),
    ("`md/governance/` holds only `README.md` and the five governing documents", "R11", governance_only),
    ("A repo with a build file at its root or in a folder directly in it (`mix.exs`, `package.json`, `pyproject.toml` and the like) has `md/governance/ARCHITECTURE.md`", "R37", architecture_present),
    ("`ARCHITECTURE.md` has sections `## 1.` to `## 5.` in order; in a repo with a build file, sections 1 to 4 hold text; each decision opens with its status line, `*<status> · YYYY-MM-DD*`, and none is marked superseded", "R10, R35, R37", architecture_form),
    ("If the repo has `openspec/`, it holds `config.yaml`, `specs/` and `changes/`", "R42", openspec_layout),
    ("Each spec in `openspec/specs/` has a Purpose, and each of its scenarios a `- **Test:**` line naming files that exist, or `none`", "R43", spec_form),
    ("Each scenario in `openspec/specs/` and in an open change has an ID label; in `openspec/specs/` no label is used twice and each is cited in the test files its `Test:` line names, and no file cites a label the specs do not have", "R48", check_test_links.findings),
    ("No pinned template block from before 2026-11-24 is left in `md/`", "R7", leftover_pins),
    ("No date or session id in `state.md` or `AGENTS.md`, except in a path or on a line marked `<!-- dated -->`", "R20, R30, R32", dated_lines),
    ("`md/docs/repo-template-sync.md` has a `synced:` commit", "R31", sync_record),
    ("No change to `template/` or `README.md` here since that commit (skipped for repo-template itself)", "R31", sync_current),
]


def table():
    rows = ["| Check | Rule |", "| --- | --- |"] + [f"| {d} | {rule} |" for d, rule, _ in CHECKS]
    return "\n".join(rows)


def main(argv):
    if "--list-checks" in argv:
        print(table())
        return 0
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    root = argv[0] if argv else "."
    if not os.path.isdir(root):
        print("no such directory: " + root, file=sys.stderr)
        return 2
    findings = [f for _, _, check in CHECKS for f in check(root)]
    for f in findings:
        print(f)
    if findings:
        print(f"{len(findings)} finding(s)")
        return 1
    print("layout ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
