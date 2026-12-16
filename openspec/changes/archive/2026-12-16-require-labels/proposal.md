## Why

Labels were optional, so a new spec could be written without them and nothing said so. Labelling one repo's 199 scenarios afterwards took a thread of its own, and showed what the labels are for: 50 scenarios had no check that could fail, and four disagreed with the app. A label costs nothing while a scenario is being written.

## What Changes

- **BREAKING** Every scenario has an ID label (R48). The check reports one without, in `openspec/specs/` and in an open change, where a new scenario is written first.
- A spec with no labels at all is one finding, not one for each scenario.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `test-links`: a scenario without a label is reported wherever it is, and no longer only beside labelled ones.

## Impact

`bin/check_test_links.py`, the check's line in `bin/check_layout.py`, their tests, the README (R48 and the check table), and `template/openspec/`. No client repo's live spec is known to lack labels; three open changes do.
