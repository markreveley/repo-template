# openspec/

What the software does, and each planned change to it, in
[OpenSpec](https://github.com/Fission-AI/OpenSpec)'s layout. Any repo with
code it runs has this folder, from its first script on, and it covers only
that code (repo-template R42). This file is the rules
for it; it is not copied into the repo.

**Belongs here:** what the software does now, one spec per capability; a change
to that, from the proposal until it is archived.

**Does not:** how to use or work on the software (`md/docs/`), a data format
(`md/governance/SCHEMA.md`), how it is built (`md/governance/ARCHITECTURE.md`),
work that leaves its behavior as it is (`md/plans/`), the order of the work
(the steps of a matter; repo-template R45).

**Setting it up:**

1. `npm install -g @fission-ai/openspec`. Set `OPENSPEC_TELEMETRY=0`.
2. `openspec init --tools none` at the root. `none` because the working rules
   are in `AGENTS.md`, which every agent reads; a repo may add the tool's own
   skills.
3. Replace `openspec/config.yaml` with the one beside this file, and fill in
   its placeholder.
4. Add the `openspec/` lines to `AGENTS.md` and `README.md`
   (`template/AGENTS.md`, `template/README.md`).

**Names:** a capability is a noun phrase for what it covers
(`calendar-reminders`); a change is a verb phrase for what it does
(`add-calendar-reminders`). `openspec archive` puts the date in front of a
finished change's name, in UTC: set `TZ` for the local date.

**A spec,** `openspec/specs/<capability>/spec.md`:

```
# <capability> Specification

## Purpose
<why the capability exists, and for whom>

## Requirements

### Requirement: [AUTH-3] <name>
<what the software SHALL do, seen from outside it>

#### Scenario: [AUTH-3.1] <name>
- **WHEN** <what happens>
- **THEN** <what can be observed>
- **Test:** `<path from the root of the file that checks it>`, or none
```

**ID labels** (repo-template R48). Every scenario has one, written with it in
the change's `specs/`, and the test that checks the scenario says `[AUTH-3.1]`
in a comment. Requirement 3's scenarios are 3.1, 3.2 and on. Pick a prefix no
other spec in the repo uses, and never give a label to another scenario.
`/check-layout` reports a scenario without a label, one no test cites, and a
citation of a scenario that is gone.

`grep -rn "Test:\*\* none" openspec/specs` lists what nothing checks. A new or
changed scenario gets its test in the same change.

**Other specs** (repo-template R49). A change often makes a scenario untrue in
a spec it is not about: a fourth tab, and a scenario elsewhere that says three.
Before finishing, search `openspec/specs/` for what the change added, renamed,
counted or removed, and look up the scenario behind every test whose expected
result had to be edited. Correct them in the same change.

**A change,** `openspec/changes/<name>/`, started with
`openspec new change <name>`:

- `proposal.md`: why, and what changes.
- `specs/<capability>/spec.md`: the requirements added, changed or removed.
- `design.md`: the decisions, when there are any. One that binds later work
  moves to `ARCHITECTURE.md` (repo-template R46).
- `tasks.md`: the work, in order.

Before pushing: `openspec validate --all --strict`. It also fails a Purpose
shorter than 50 characters and a requirement longer than 500. When the change
is finished: `openspec archive <name>`, then validate again.

**A repo that already has software** writes a capability's spec in the first
change that touches it, not all of them at once (repo-template R47).
