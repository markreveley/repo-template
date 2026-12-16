"""Tests for bin/check_layout.py and bin/client_sync.py, in throwaway repos. Run: python3 -m unittest discover tests"""
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
sys.path.insert(0, os.path.join(HERE, "bin"))
import check_layout  # noqa: E402
import client_sync  # noqa: E402


def run(mod, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = mod.main(list(args))
    return code, out.getvalue()


def write(root, rel, text):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(text)


class ClientRepo(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root)

    def findings(self):
        code, out = run(check_layout, self.root)
        return code, [l for l in out.splitlines() if not l.endswith("finding(s)") and l != "layout ok"]

    def test_init_gives_a_passing_repo(self):
        self.assertEqual(run(client_sync, "--init", "--archive=owner/archive", self.root)[0], 0)
        code, found = self.findings()
        self.assertEqual((code, found), (0, []))
        for f in ("README.md", "AGENTS.md", "CLAUDE.md", "state.md", "next.md", ".gitignore", "md/plans/README.md"):
            self.assertTrue(os.path.isfile(os.path.join(self.root, f)), f)
        self.assertFalse(os.path.exists(os.path.join(self.root, "md/governance/POLICY.md")))

    def test_init_does_not_overwrite(self):
        write(self.root, "README.md", "mine\n")
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        with open(os.path.join(self.root, "README.md")) as f:
            self.assertEqual(f.read(), "mine\n")

    def test_empty_dir(self):
        code, found = self.findings()
        self.assertEqual(code, 1)
        self.assertIn("missing at root: next.md", found)
        self.assertIn("no md/ folder", found)

    def test_dated_lines(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "state.md", "---\ntype: handoff\nupdated: 2026-11-25\n---\n\n# State\n\n"
              "- On 2026-11-25 the bridge was rebuilt.\n"
              "- Moved here by session_019EzEoMb71e8tRnf.\n"
              "- The plan is md/plans/2026-11-23-derived-index/derived-index.md.\n"
              "- The grant closes December 1. <!-- dated -->\n"
              "```\ngit log --since=2026-11-01\n```\n")
        code, found = self.findings()
        self.assertEqual(code, 1)
        self.assertEqual([f.split(":")[1] for f in found], ["8", "9"])

    def test_old_handoff_pair(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        os.remove(os.path.join(self.root, "next.md"))
        write(self.root, "next-agents.md", "x")
        write(self.root, "next-operator.md", "x")
        found = self.findings()[1]
        self.assertEqual(len([f for f in found if "old handoff files" in f]), 1)
        self.assertFalse(any(f.startswith("loose document") for f in found))

    def test_archive_repo_must_be_named(self):
        run(client_sync, "--init", self.root)
        _, found = self.findings()
        self.assertTrue(any("R39" in f for f in found))
        run(client_sync, "--init", "--archive=LOCAL.md", self.root)
        _, found = self.findings()
        self.assertFalse(any("R39" in f for f in found))

    def test_root_document_listed_as_exception(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "MANIFEST.md", "x")
        write(self.root, "notes.md", "x")
        _, found = self.findings()
        self.assertTrue(any("MANIFEST.md" in f for f in found))
        agents = os.path.join(self.root, "AGENTS.md")
        with open(agents, "a") as f:
            f.write("\n## Exceptions to repo-template\n\n- R3: `MANIFEST.md` sits at the root, because other repos link to it there.\n")
        _, found = self.findings()
        self.assertFalse(any("MANIFEST.md" in f for f in found))
        self.assertTrue(any("notes.md" in f for f in found))

    def test_leftover_beside_next(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "next-agents.md", "x")
        self.assertEqual(self.findings()[1], ["leftover handoff file: next-agents.md (merge its steps into next.md and its state into state.md with /update-next, then delete it; R30)"])

    def test_state_still_in_agents(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        os.remove(os.path.join(self.root, "state.md"))
        write(self.root, "AGENTS.md", "# x\n\n## State\n\n- y\n")
        found = self.findings()[1]
        self.assertTrue(any("move the State" in f and "AGENTS.md" in f for f in found), found)

    def test_readme_without_link(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "md/plans/README.md", "# plans/\n")
        self.assertEqual(len([f for f in self.findings()[1] if "does not link" in f]), 1)

    def test_migrate_strips_pins_and_empty_governing_docs(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        pin = "\n---\n\n<!-- pinned from repo-template md/plans/README.md @ abc1234; refresh -->\n## About this folder\ntext\n"
        write(self.root, "md/plans/README.md", "# plans/\n\nOurs.\n" + pin)
        write(self.root, "md/governance/POLICY.md", "# Policy\n" + pin)
        write(self.root, "md/governance/SCHEMA.md", "# Schema\n\nReal content.\n" + pin)
        self.assertTrue(any("pinned template block" in f for f in self.findings()[1]))
        run(client_sync, "--migrate", "--archive=owner/archive", self.root)
        with open(os.path.join(self.root, "md/plans/README.md")) as f:
            text = f.read()
        self.assertIn("Ours.", text)
        self.assertNotIn("pinned from", text)
        self.assertIn("template/md/plans/README.md", text)
        self.assertFalse(os.path.exists(os.path.join(self.root, "md/governance/POLICY.md")))
        with open(os.path.join(self.root, "md/governance/SCHEMA.md")) as f:
            self.assertEqual(f.read(), "# Schema\n\nReal content.\n")
        self.assertEqual(self.findings(), (0, []))

    def test_analysis_folder_is_reported_then_removed(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        self.assertFalse(os.path.exists(os.path.join(self.root, "md/analysis")))
        write(self.root, "md/analysis/README.md", "# analysis/\n")
        write(self.root, "md/analysis/2026-01-01-x/x.md", "# x\n")
        self.assertTrue(any("md/analysis/ exists" in f for f in self.findings()[1]))
        code, out = run(client_sync, "--migrate", "--archive=owner/archive", self.root)
        self.assertIn("holds 1 item(s)", out)
        self.assertTrue(os.path.isdir(os.path.join(self.root, "md/analysis")))
        shutil.rmtree(os.path.join(self.root, "md/analysis/2026-01-01-x"))
        run(client_sync, "--migrate", "--archive=owner/archive", self.root)
        self.assertFalse(os.path.exists(os.path.join(self.root, "md/analysis")))
        self.assertEqual(self.findings(), (0, []))

    def test_sync_report_and_mark(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        self.assertEqual(run(client_sync, self.root)[0], 0)
        try:
            last = client_sync.git("log", "-1", "--format=%H", "--", *client_sync.WATCHED).strip()
            older = client_sync.git("rev-parse", last + "~1").strip()
        except RuntimeError:
            self.skipTest("repo-template clone is too shallow; fetch more history")
        client_sync.write_sync_record(self.root, older)
        code, out = run(client_sync, "--names", self.root)
        self.assertEqual(code, 1)
        self.assertIn("changed ", out)
        self.assertTrue(any("changed since" in f for f in self.findings()[1]))
        self.assertEqual(run(client_sync, "--mark", self.root)[0], 0)
        self.assertEqual(client_sync.synced_commit(self.root), client_sync.head())

    ARCH = ("# x: architecture\n\n> Status: built · 2026-01-01 · describes what is built\n\n"
            "## 1. Thesis\n\nA thing.\n\n## 2. Parts\n\nTwo parts.\n\n## 3. Flow\n\nIn, then out.\n\n"
            "## 4. Boundaries and invariants\n\nOne rule.\n\n## 5. Decisions\n\n### D1. A choice\n\n"
            "*accepted · 2026-01-01*\n\nThe choice, the alternatives, why.\n")

    def test_code_repo_needs_architecture(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "core/mix.exs", "")
        self.assertTrue(any("core/mix.exs" in f and "R37" in f for f in self.findings()[1]))
        write(self.root, "md/governance/ARCHITECTURE.md", self.ARCH)
        self.assertEqual(self.findings(), (0, []))

    def test_architecture_form(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "mix.exs", "")
        write(self.root, "md/governance/ARCHITECTURE.md", self.ARCH.replace("Two parts.\n", ""))
        self.assertTrue(any("section 2 is empty" in f for f in self.findings()[1]))
        write(self.root, "md/governance/ARCHITECTURE.md", self.ARCH.replace("*accepted · 2026-01-01*\n\n", ""))
        self.assertTrue(any("D1 does not open with its status line" in f for f in self.findings()[1]))
        write(self.root, "md/governance/ARCHITECTURE.md", self.ARCH.replace("## 3. Flow", "## Flow"))
        self.assertTrue(any("not '## 1.' to '## 5.'" in f for f in self.findings()[1]))

    def test_superseded_decision_is_reported(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "md/governance/ARCHITECTURE.md", self.ARCH.replace("*accepted · 2026-01-01*", "*superseded by D2 · 2026-01-01*"))
        found = self.findings()[1]
        self.assertEqual(len(found), 1, found)
        self.assertIn("D1 is marked superseded; delete it", found[0])

    def test_old_status_line_is_reported(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "md/governance/ARCHITECTURE.md",
              self.ARCH.replace("*accepted · 2026-01-01*", "*accepted · 2026-01-01 · analysis: none · thread: none · claims: none*"))
        found = self.findings()[1]
        self.assertEqual(len(found), 1, found)
        self.assertIn("still carries analysis", found[0])

    def test_links_into_the_archive_repo(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "md/plans/2026-01-01-x/x.md",
              "# x\n\n> Status: proposed · 2026-01-01 · from [a](https://github.com/owner/archive/blob/main/a.md)\n\n"
              "See [another repo](https://github.com/owner/archive-tools) and [the org](https://github.com/owner).\n")
        write(self.root, "next.md", "# Next\n\n1. **(operator)** Read [it](https://GitHub.com/owner/archive#x).\n")
        found = [f for f in self.findings()[1] if "R40" in f]
        self.assertEqual([f.split(":")[0] + ":" + f.split(":")[1] for f in found], ["md/plans/2026-01-01-x/x.md:3", "next.md:3"])

    def test_archive_named_in_local_md(self):
        run(client_sync, "--init", "--archive=LOCAL.md", self.root)
        write(self.root, "md/docs/x.md", "# x\n\n[a](https://github.com/owner/private-archive/tree/main/a)\n")
        self.assertEqual(self.findings(), (0, []))
        write(self.root, "LOCAL.md", "# Local\n\n- Archive repo: `owner/private-archive`\n")
        self.assertEqual([f.split(":")[0] for f in self.findings()[1]], ["md/docs/x.md"])

    def test_own_archive_may_link_to_itself(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        agents = os.path.join(self.root, "AGENTS.md")
        with open(agents) as f:
            text = f.read().replace("- Archive repo: `owner/archive`", "- Archive repo: `owner/archive` (this repo)")
        with open(agents, "w") as f:
            f.write(text)
        write(self.root, "md/docs/x.md", "# x\n\n[a](https://github.com/owner/archive/blob/main/a.md)\n")
        self.assertEqual(self.findings(), (0, []))

    def test_docs_only_repo_may_leave_sections_empty(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "md/governance/ARCHITECTURE.md", self.ARCH.replace("Two parts.\n", ""))
        self.assertEqual(self.findings(), (0, []))

    SPEC = ("# greeting Specification\n\n## Purpose\n\nPeople like to be greeted.\n\n## Requirements\n\n"
            "### Requirement: [GREET-1] Greeting\nThe app SHALL greet.\n\n"
            "#### Scenario: [GREET-1.1] Morning\n- **WHEN** it opens\n- **THEN** it greets\n- **Test:** `tests/greet.py`\n\n"
            "#### Scenario: [GREET-1.2] Night\n- **WHEN** it is late\n- **THEN** it whispers\n- **Test:** none\n")

    def openspec_repo(self, spec):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        write(self.root, "openspec/config.yaml", "schema: spec-driven\n")
        write(self.root, "openspec/changes/archive/.gitkeep", "")
        write(self.root, "openspec/specs/greeting/spec.md", spec)
        write(self.root, "tests/greet.py", "# [GREET-1.1]\n")

    def test_init_leaves_openspec_out(self):
        run(client_sync, "--init", "--archive=owner/archive", self.root)
        self.assertFalse(os.path.exists(os.path.join(self.root, "openspec")))

    def test_openspec_passes(self):
        self.openspec_repo(self.SPEC)
        self.assertEqual(self.findings(), (0, []))

    def test_openspec_folder_incomplete(self):
        self.openspec_repo(self.SPEC)
        shutil.rmtree(os.path.join(self.root, "openspec/changes"))
        found = self.findings()[1]
        self.assertEqual(len(found), 1, found)
        self.assertIn("openspec/ has no changes", found[0])

    def test_spec_form(self):
        for old, new, want in [
            ("People like to be greeted.\n", "", "no Purpose"),
            ("- **Test:** none\n", "", "Night' has no"),
            ("- **Test:** `tests/greet.py`\n", "", "Morning' has no"),
            ("`tests/greet.py`", "`tests/gone.py`", "names tests/gone.py, which does not exist"),
            ("**Test:** none", "**Test:** by hand", "names no file in backticks"),
        ]:
            with self.subTest(want):
                self.openspec_repo(self.SPEC.replace(old, new))
                found = self.findings()[1]
                self.assertEqual(len(found), 1, found)
                self.assertIn(want, found[0])

    def test_an_open_change_may_lack_tests(self):
        self.openspec_repo(self.SPEC)
        write(self.root, "openspec/changes/add-x/specs/greeting/spec.md", "## ADDED Requirements\n\n### Requirement: [GREET-2] X\nIt SHALL x.\n\n#### Scenario: [GREET-2.1] X\n- **WHEN** x\n- **THEN** x\n")
        self.assertEqual(self.findings(), (0, []))


class ThisRepo(unittest.TestCase):
    def test_repo_template_passes(self):
        self.assertEqual(run(check_layout, HERE)[0], 0)

    def test_readme_table_matches_checks(self):
        with open(os.path.join(HERE, "README.md")) as f:
            m = re.search(r"<!-- checks:start -->\n(.*?)\n<!-- checks:end -->", f.read(), re.S)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1).strip(), check_layout.table())


if __name__ == "__main__":
    unittest.main()
