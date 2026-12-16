## Decisions

- **D1. An unlabelled spec is reported even if it is old.** The rule lets it wait for the next change that touches it, and a script can't tell an old spec from a new one. One line for the whole spec keeps that bearable.
- **D2. Open changes are read too.** A scenario reaches `openspec/specs/` only when its change is archived, after its test is written. By then the label should already be cited.
- **D3. Only scenarios are required to have one,** as before: a test cites a scenario. The form labels the requirement above it as well, and the check does not ask.

## Risks

- The form still follows OpenSpec's pull request 1979, open at `a86b823` on 2026-12-16 and in no release. If it ships in another form, the labels are renamed by script.
