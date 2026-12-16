"""Tests for bin/check_test_links.py, in throwaway repos. Each cites the scenario it checks in openspec/specs/test-links/.
Run: python3 -m unittest discover tests"""
import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
sys.path.insert(0, os.path.join(HERE, "bin"))
import check_layout  # noqa: E402
import check_test_links  # noqa: E402

SPEC = ("# greeting Specification\n\n## Purpose\n\nPeople like to be greeted.\n\n## Requirements\n\n"
        "### Requirement: [GREET-1] Greeting\nThe app SHALL greet.\n\n"
        "#### Scenario: [GREET-1.1] Morning\n- **WHEN** it opens\n- **THEN** it greets\n- **Test:** `tests/greet.py`\n\n"
        "#### Scenario: [GREET-1.2] Night\n- **WHEN** it is late\n- **THEN** it whispers\n- **Test:** none\n")
UNLABELLED = SPEC.replace("[GREET-1] ", "").replace("[GREET-1.1] ", "").replace("[GREET-1.2] ", "")


class TestLinks(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root)
        self.write("openspec/specs/greeting/spec.md", SPEC)
        self.write("tests/greet.py", "# [GREET-1.1]\ndef test_morning(): pass\n")

    def write(self, rel, text):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write(text)

    def found(self):
        return check_test_links.findings(self.root)

    def one(self, *parts):
        found = self.found()
        self.assertEqual(len(found), 1, found)
        for p in parts:
            self.assertIn(p, found[0])

    def run_main(self, mod, path):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = mod.main([path])
        return code, out.getvalue()

    # [LINK-1.1], and [LINK-1.4]: Night's Test line says none
    def test_cited(self):
        self.assertEqual(self.found(), [])

    # [LINK-1.2]
    def test_not_cited(self):
        self.write("tests/greet.py", "def test_morning(): pass\n")
        self.one("openspec/specs/greeting/spec.md:12", "[GREET-1.1]", "tests/greet.py")

    # [LINK-1.2]: a longer label that starts the same is another label
    def test_a_longer_label_is_not_a_citation(self):
        self.write("openspec/specs/greeting/spec.md", SPEC.replace("[GREET-1.2]", "[GREET-1.10]"))
        self.write("tests/greet.py", "# [GREET-1.10]\n")
        self.one("does not cite [GREET-1.1]")

    # [LINK-1.3]
    def test_two_files(self):
        self.write("openspec/specs/greeting/spec.md", SPEC.replace("`tests/greet.py`", "`tests/greet.py`, `tests/more.py`"))
        self.write("tests/more.py", "")
        self.one("tests/more.py does not cite [GREET-1.1]")

    # [LINK-2.1]
    def test_dangling(self):
        self.write("tests/greet.py", "# [GREET-1.1]\n# [GREET-9.9]\n")
        self.one("tests/greet.py:2", "[GREET-9.9]")

    # [LINK-2.1]: files git ignores are not read, and a file not yet added is
    def test_dangling_in_a_git_repo(self):
        subprocess.run(["git", "init", "-q", self.root], check=True)
        self.write(".gitignore", "out/\n")
        self.write("out/x.py", "# [GREET-8.8]\n")
        self.write("src/new.py", "# [GREET-9.9]\n")
        self.one("src/new.py:1")

    # [LINK-2.2]
    def test_other_brackets(self):
        self.write("tests/greet.py", "# [GREET-1.1]\nx = '[UTF-8] [x-1] [a-z0-9]'\n")
        self.assertEqual(self.found(), [])

    # [LINK-2.3]
    def test_open_change(self):
        self.write("tests/greet.py", "# [GREET-1.1]\n# [GREET-2.1]\n")
        new = "## ADDED Requirements\n\n### Requirement: [GREET-2] X\nIt SHALL x.\n\n#### Scenario: [GREET-2.1] X\n- **WHEN** x\n- **THEN** x\n"
        self.write("openspec/changes/archive/2026-01-01-add-x/specs/greeting/spec.md", new)
        self.one("[GREET-2.1]")
        self.write("openspec/changes/add-x/specs/greeting/spec.md", new)
        self.assertEqual(self.found(), [])

    # [LINK-2.4]
    def test_requirement_label(self):
        self.write("src/app.py", "# [GREET-1]\n")
        self.assertEqual(self.found(), [])

    # [LINK-2.5]
    def test_markdown_is_not_read(self):
        self.write("md/docs/x.md", "[GREET-9.9]\n")
        self.assertEqual(self.found(), [])

    # [LINK-3.1]
    def test_used_twice(self):
        self.write("openspec/specs/parting/spec.md", SPEC.replace("GREET-1.2", "PART-1.2").replace("[GREET-1] ", "[PART-1] "))
        self.one("openspec/specs/parting/spec.md:12", "[GREET-1.1] is already used at openspec/specs/greeting/spec.md:12")

    # [LINK-3.2]
    def test_left_out(self):
        self.write("openspec/specs/greeting/spec.md", SPEC.replace("[GREET-1.2] ", ""))
        self.one("scenario 'Night' has no ID label")

    # [LINK-3.3]
    def test_no_labels(self):
        self.write("openspec/specs/greeting/spec.md", UNLABELLED)
        self.one("openspec/specs/greeting/spec.md: none of its 2 scenario(s) has an ID label")

    # [LINK-3.4]
    def test_open_change_without_labels(self):
        new = "## ADDED Requirements\n\n### Requirement: X\nIt SHALL x.\n\n#### Scenario: Xing\n- **WHEN** x\n- **THEN** x\n"
        self.write("openspec/changes/archive/2026-01-01-add-x/specs/greeting/spec.md", new)
        self.assertEqual(self.found(), [])
        self.write("openspec/changes/add-x/specs/greeting/spec.md", new)
        self.one("openspec/changes/add-x/specs/greeting/spec.md", "has an ID label")
        self.write("openspec/changes/add-x/specs/greeting/spec.md", new + "\n#### Scenario: [GREET-2.2] Y\n- **WHEN** y\n- **THEN** y\n")
        self.one("openspec/changes/add-x/specs/greeting/spec.md:6", "'Xing' has no ID label")

    # [LINK-2.1]: labels that only an open change has are followed too
    def test_dangling_with_labels_only_in_a_change(self):
        shutil.rmtree(os.path.join(self.root, "openspec/specs"))
        self.write("openspec/changes/add-x/specs/greeting/spec.md", SPEC)
        self.write("tests/greet.py", "# [GREET-9.9]\n")
        self.one("tests/greet.py:1", "[GREET-9.9]")

    # [LINK-4.1]
    def test_exit_codes(self):
        self.assertEqual(self.run_main(check_test_links, self.root), (0, "test links ok\n"))
        self.write("tests/greet.py", "")
        self.assertEqual(self.run_main(check_test_links, self.root)[0], 1)
        self.assertEqual(self.run_main(check_test_links, os.path.join(self.root, "gone"))[0], 2)

    # [LINK-4.2]
    def test_layout_check_reports_it(self):
        self.write("tests/greet.py", "")
        self.assertIn(self.found()[0], self.run_main(check_layout, self.root)[1].splitlines())


if __name__ == "__main__":
    unittest.main()
