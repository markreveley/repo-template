# test-links Specification

## Purpose

Shows that each behavior a spec describes has a test, and which one, so that the operator need not read the tests to know it.

## Requirements

### Requirement: [LINK-1] A labelled scenario is cited by its test
The check SHALL report each scenario with an ID label whose `Test:` line names a file that does not contain the label in square brackets. An ID label is a word in square brackets at the start of the heading's name that starts with a letter, contains a hyphen and ends in a number. A scenario whose `Test:` line says `none` SHALL need no citation.

#### Scenario: [LINK-1.1] Cited
- **WHEN** a scenario is labelled `[GREET-1.1]` and the file its `Test:` line names contains `[GREET-1.1]`
- **THEN** nothing is reported
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-1.2] Not cited
- **WHEN** the file does not contain `[GREET-1.1]`
- **THEN** the scenario is reported with its spec, line and label, and the file that should cite it
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-1.3] Two test files
- **WHEN** a `Test:` line names two files and one of them does not cite the label
- **THEN** that one is reported
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-1.4] No test
- **WHEN** a labelled scenario's `Test:` line says `none`
- **THEN** nothing is reported for it
- **Test:** `tests/test_test_links.py`

### Requirement: [LINK-2] A citation names something in the specs
The check SHALL report each citation in a file of the repo whose label is in no spec, when the specs use that label's prefix. It SHALL accept a label that is only in an open change, and SHALL not read Markdown files, `openspec/` or files git ignores.

#### Scenario: [LINK-2.1] The scenario is gone
- **WHEN** a test cites `[GREET-9.9]`, the specs have `GREET` labels, and none is `GREET-9.9`
- **THEN** the citation is reported with its file and line
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-2.2] Brackets that are not a citation
- **WHEN** a file contains `[UTF-8]` and no label in the specs starts `UTF-`
- **THEN** nothing is reported
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-2.3] A change still open
- **WHEN** a test cites a label that only an open change's spec has
- **THEN** nothing is reported
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-2.4] A requirement's label
- **WHEN** a file cites the label of a requirement
- **THEN** nothing is reported
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-2.5] A document names a label
- **WHEN** a Markdown file contains `[GREET-9.9]`
- **THEN** nothing is reported
- **Test:** `tests/test_test_links.py`

### Requirement: [LINK-3] Labels are whole and unique
The check SHALL report a label that two headings in `openspec/specs/` share, in one spec or in two. It SHALL report each scenario without a label in `openspec/specs/` and in an open change. Where no scenario in a spec has one, it SHALL report the spec once, with how many scenarios it has. It SHALL not read archived changes.

#### Scenario: [LINK-3.1] A label used twice
- **WHEN** scenarios in two specs are both labelled `[GREET-1.1]`
- **THEN** the second is reported, naming where the first is
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-3.2] A scenario left out
- **WHEN** one scenario in a spec has a label and another has none
- **THEN** the one without is reported
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-3.3] A spec with no labels
- **WHEN** no scenario in a spec has a label
- **THEN** the spec is reported in one finding that says how many scenarios it has
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-3.4] An open change
- **WHEN** a scenario in an open change has no label, and neither has one in an archived change
- **THEN** only the one in the open change is reported
- **Test:** `tests/test_test_links.py`

### Requirement: [LINK-4] Running it
The check SHALL print one line per finding and exit 1, print `test links ok` and exit 0 when there are none, and exit 2 when the directory does not exist. The layout check SHALL report the same findings.

#### Scenario: [LINK-4.1] Run on its own
- **WHEN** the script is run on a repo with a finding, a repo with none, and a directory that does not exist
- **THEN** it exits 1, 0 and 2
- **Test:** `tests/test_test_links.py`

#### Scenario: [LINK-4.2] Run by the layout check
- **WHEN** the layout check runs on a repo where a labelled scenario is not cited
- **THEN** the finding is in its output
- **Test:** `tests/test_test_links.py`
