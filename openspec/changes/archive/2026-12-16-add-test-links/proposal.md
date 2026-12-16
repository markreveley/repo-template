## Why

A scenario names the file that tests it (R43), and the layout check confirms only that the file exists. Nothing shows which test in that file checks the scenario, or that any does: a file can be named by fifteen scenarios and test fourteen. Agents write most of the tests and the operator does not read them, so the link is how he knows a behavior has a test at all.

## What Changes

- A scenario may carry an ID label in its heading, `#### Scenario: [AUTH-3.1] Wrong password`, and the test that checks it cites the label in a comment, `# [AUTH-3.1]`.
- A new script, `bin/check_test_links.py`, reports a labelled scenario whose test file does not cite it, a citation that names no scenario, and a label used twice.
- The layout check runs it, so every client repo gets it.
- Labels are opt-in, one capability at a time. A spec with none is checked as before.

## Capabilities

### New Capabilities

- `test-links`: the link between a scenario and the test that checks it, followed both ways.

### Modified Capabilities

None.

## Impact

`bin/check_test_links.py` (new), `bin/check_layout.py` (one more check), their tests, the README (R48 and the check table) and `template/openspec/README.md`. No client repo has labels, so none gets a new finding.
