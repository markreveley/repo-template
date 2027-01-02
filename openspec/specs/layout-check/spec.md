# layout-check Specification

## Purpose

Tells the operator, and an agent opening a repo, where the repo departs from repo-template's rules, so that every client repo keeps the same layout and nobody has to read one to find out.

## Requirements

### Requirement: [LAY-1] The root's required files
The check SHALL report each of `README.md`, `AGENTS.md`, `CLAUDE.md` and `state.md` that is missing at the root, and a repo with no `md/` folder. Where `state.md` is missing and `AGENTS.md` or a `next.md` holds a `## State` section, the finding SHALL say to move that section into `state.md`.

#### Scenario: [LAY-1.1] An empty directory
- **WHEN** the check runs on an empty directory
- **THEN** it reports `README.md`, `AGENTS.md`, `CLAUDE.md` and `state.md` as missing and that there is no `md/` folder, and no finding names a file of next steps
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-1.2] State kept in another file
- **WHEN** `state.md` is missing and `AGENTS.md` has a `## State` section
- **THEN** a finding names `AGENTS.md` and says to move the State into `state.md`
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-2] No file of next steps at the root
The check SHALL report a `next.md`, `next-agents.md` or `next-operator.md` at the root in one finding for the repo. The finding SHALL name each of the three that is there and say where its steps go: onto the matter each serves, or into an issue in `md/issues/`. The check SHALL not report such a file as a loose document, and SHALL not read it for dates. It SHALL report nothing when none of the three is there.

#### Scenario: [LAY-2.1] A repo with none
- **WHEN** the check runs on a repo just started from the template
- **THEN** the repo has no `next.md`, and the check prints `layout ok`
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-2.2] A next.md is left
- **WHEN** a repo that otherwise passes has a `next.md` that holds a step with a date in it and a `## State` section
- **THEN** the check reports one finding and no other: it names the file, says that each step goes onto the matter it serves or into an issue in `md/issues/`, and says that the file is then deleted
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-2.3] The older pair, and all three
- **WHEN** a repo that otherwise passes has `next-agents.md` and `next-operator.md`, and then a `next.md` as well
- **THEN** each time the check reports one finding and no other, which names every one of the files that is there
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-3] No other document at the root
The check SHALL report each other `.md` file at the root, except `LOCAL.md`, `LICENSE.md`, `CHANGELOG.md` and the files named in backticks on an R3 bullet under `## Exceptions to repo-template` in `AGENTS.md`.

#### Scenario: [LAY-3.1] Listed and not listed
- **WHEN** `MANIFEST.md` and `notes.md` are at the root, and `AGENTS.md` then lists `MANIFEST.md` as an exception to R3
- **THEN** `MANIFEST.md` is reported before it is listed and not after, and `notes.md` is still reported
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-4] CLAUDE.md imports AGENTS.md
The check SHALL report a `CLAUDE.md` that has no line starting `@AGENTS.md`.

#### Scenario: [LAY-4.1] No import
- **WHEN** `CLAUDE.md` holds rules of its own and no such line
- **THEN** it is reported
- **Test:** none

### Requirement: [LAY-5] The archive repo is named
The check SHALL report an `AGENTS.md` that has neither a line that names the repo's archive repo as `<owner>/<repo>` nor one that says it is named in `LOCAL.md`.

#### Scenario: [LAY-5.1] Named in LOCAL.md
- **WHEN** a repo's `AGENTS.md` leaves the archive repo unnamed, and then says it is named in `LOCAL.md`
- **THEN** a finding that cites R39 is reported before, and none after
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-6] No link into the archive repo
The check SHALL report each line of a tracked Markdown file, other than `LOCAL.md`, that links into the archive repo `AGENTS.md` names, or the one `LOCAL.md` names when `AGENTS.md` says it is named there. It SHALL not report a link to a repo whose name only starts with the archive repo's. It SHALL report no link when the repo is its own archive, or when the archive repo is named nowhere on the machine.

#### Scenario: [LAY-6.1] A link in a plan and in state.md
- **WHEN** a plan links into `owner/archive` on its third line and also links to `owner/archive-tools` and to `owner`, and `state.md` links into `owner/archive` on its third line with the host written `GitHub.com`
- **THEN** those two lines are reported, each with its file and line, and nothing else is
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-6.2] The archive repo is named in LOCAL.md
- **WHEN** `AGENTS.md` says the archive repo is named in `LOCAL.md`, and a document links into `owner/private-archive`
- **THEN** nothing is reported while there is no `LOCAL.md`, and the document is reported once `LOCAL.md` names that repo
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-6.3] A repo that is its own archive
- **WHEN** `AGENTS.md` names the archive repo with "(this repo)" and a document links into it
- **THEN** nothing is reported
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-7] The md/ folder
The check SHALL report each of the six default folders missing from `md/`, an `md/analysis/` folder, a folder directly in `md/` with no `README.md`, a `.md` file directly in `md/` other than its README, and a file in `md/governance/` that is neither its README nor a governing document. It SHALL report `md/README.md`, and a default folder's README, that does not link to repo-template's rules for it.

#### Scenario: [LAY-7.1] An analysis folder
- **WHEN** `md/analysis/` exists
- **THEN** it is reported, and the check passes once the folder is gone
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-7.2] A folder README without its link
- **WHEN** `md/plans/README.md` does not link to its rules
- **THEN** one finding says so
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-7.3] A default folder is missing
- **WHEN** `md/` has no `tested/` folder
- **THEN** the folder is reported
- **Test:** none

#### Scenario: [LAY-7.4] A file out of place
- **WHEN** a `.md` file sits directly in `md/`, and `md/governance/` holds a file that is not a governing document
- **THEN** each is reported
- **Test:** none

### Requirement: [LAY-8] ARCHITECTURE.md
The check SHALL report a repo with a build file, at its root or in a folder directly in it, that has no `md/governance/ARCHITECTURE.md`. Where the file exists, it SHALL report sections that are not `## 1.` to `## 5.` in order, a decision that does not open with its status line, and a decision marked superseded or still carrying its analysis in that line. In a repo with a build file it SHALL report a section from 1 to 4 that holds no text.

#### Scenario: [LAY-8.1] A repo that builds code
- **WHEN** `core/mix.exs` exists and there is no `ARCHITECTURE.md`
- **THEN** a finding names the build file and R37, and the check passes once the file is written in its form
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-8.2] Out of form
- **WHEN**, in a repo with a build file, section 2 is empty, or a decision has no status line, or a section's heading has no number
- **THEN** each is reported
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-8.3] A superseded decision
- **WHEN** a decision's status line says it is superseded
- **THEN** one finding says to delete it
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-8.4] An old status line
- **WHEN** a decision's status line still names an analysis, a thread and claims
- **THEN** one finding says that it still carries them
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-8.5] A repo with no build file
- **WHEN** its `ARCHITECTURE.md` has an empty section 2
- **THEN** nothing is reported
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-9] OpenSpec
The check SHALL read `openspec/` only where a repo has one. There it SHALL report a missing `config.yaml`, `specs/` or `changes/`, a spec in `openspec/specs/` with no text under Purpose, a scenario there with no `- **Test:**` line, and a `Test:` line that names a file that does not exist or that names no file and does not say `none`. It SHALL not ask a scenario in an open change for a `Test:` line. It SHALL also report what the test-links check finds.

#### Scenario: [LAY-9.1] A repo without openspec/
- **WHEN** a repo is started from the template
- **THEN** it has no `openspec/`, and nothing is reported
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-9.2] A whole one
- **WHEN** a repo has `openspec/` with its config, a changes folder and a spec in form whose test cites its label
- **THEN** nothing is reported
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-9.3] A part is missing
- **WHEN** `openspec/changes/` is removed
- **THEN** one finding says that `openspec/` has no changes
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-9.4] A spec out of form
- **WHEN** a spec has no text under Purpose, or a scenario has no `Test:` line, or a `Test:` line names a file that does not exist, or one names no file and does not say `none`
- **THEN** each is one finding, which says which it is
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-9.5] An open change without tests
- **WHEN** a labelled scenario in an open change has no `Test:` line
- **THEN** nothing is reported
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-10] No pinned template block
The check SHALL report each Markdown file under `md/` that holds a block pinned from repo-template's text.

#### Scenario: [LAY-10.1] A pinned block
- **WHEN** a folder's README holds one
- **THEN** a finding says so, and the check passes once the block is stripped
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-11] No history in state.md or AGENTS.md
The check SHALL report each line of `state.md` and `AGENTS.md`, outside the frontmatter and code fences, that holds a date or a session id. It SHALL not report a date that is part of a path or a file name, nor a line marked `<!-- dated -->`.

#### Scenario: [LAY-11.1] Dates in state.md
- **WHEN** `state.md` has a date in its frontmatter, a line with a date, a line with a session id, a line with a dated path, a line marked `<!-- dated -->` and a date inside a code fence
- **THEN** the line with the date and the line with the session id are reported, each with its file and line, and no other
- **Test:** `tests/test_tools.py`

### Requirement: [LAY-12] The sync record
The check SHALL report a repo whose `md/docs/repo-template-sync.md` has no `synced:` line with a commit, a synced commit that repo-template does not have, and a repo whose synced commit is older than the last change to `template/` or `README.md` in repo-template. It SHALL skip the last of these for repo-template itself.

#### Scenario: [LAY-12.1] Behind
- **WHEN** a repo's record names the commit before the last change to `template/` or `README.md`
- **THEN** a finding says that repo-template changed since the repo's last sync
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-12.2] No record
- **WHEN** a repo has no `md/docs/repo-template-sync.md`
- **THEN** a finding says so
- **Test:** none

### Requirement: [LAY-13] Running it
The check SHALL print one line for each finding, then how many there are, and exit 1. It SHALL print `layout ok` and exit 0 when there are none, and exit 2 when the directory does not exist. With `--list-checks` it SHALL print the table of its checks, each with the rule it enforces, which the README shows.

#### Scenario: [LAY-13.1] Nothing to report
- **WHEN** the check runs on a repo just started from the template
- **THEN** it prints `layout ok` and exits 0
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-13.2] Findings, and no directory
- **WHEN** the check runs on an empty directory, and on a path that does not exist
- **THEN** the first prints its findings, then their count, and exits 1, and the second exits 2
- **Test:** `tests/test_tools.py`

#### Scenario: [LAY-13.3] The table
- **WHEN** the README's table of checks is compared with what the check lists
- **THEN** the two are the same
- **Test:** `tests/test_tools.py`
