## MODIFIED Requirements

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
