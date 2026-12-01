# Rules that are unclear or contradict each other when direction is made a client repo

| checked | at commit | rechecked | reported |
|---|---|---|---|
| the README's rules and `template/`, read against direction's `agents.md` and root | `74b35bf` (direction at `16a5259`) | not yet | here only |

Found while working out how to make direction a client repo. The operator asked for the contradictions and gaps to be fixed in repo-template.

1. **Which rules go in `AGENTS.md` and which in `POLICY.md`.**
   - Where: README R4 ("Rules live in `AGENTS.md`") and R32; R10; `template/md/governance/POLICY.md` ("The rules in force"); `template/AGENTS.md`, "Read first" item 3 and "This repo's own rules".
   - Expected: one line that says which rules belong in each, so every repo splits the same way.
   - Observed: both files are described as holding the repo's rules. Nothing says when a rule belongs in `POLICY.md` instead of `AGENTS.md`, so a repo can keep all of its policy in `AGENTS.md` (direction's 221-line `agents.md` does) and still follow R4 and R32.
   - Proposed: `AGENTS.md` holds how to work in the repo (what to read first, where things are, committing, tests, the repo's own working rules); numbered rules about what the repo holds go in `POLICY.md`, formats in `SCHEMA.md`, and methods in `PROCEDURE.md`. The operator agreed to this split for direction.
   - Status: fixed: R4 now says what `AGENTS.md` holds and sends numbered rules, formats and methods to `POLICY.md`, `SCHEMA.md` and `PROCEDURE.md`.

2. **No history in `AGENTS.md` is checked only for dates.**
   - Where: R32; `bin/check_layout.py`, the date check.
   - Expected: no history in `AGENTS.md` at all. The operator's reason: it adds to every agent's context for no gain.
   - Observed: the check finds dates and session ids, but not history written without a date ("before X was merged", "older days keep their form"). Direction's file also escapes the check entirely because it is named `agents.md`, which the check reports only as a loose document.
   - Status: open. The rule is clear; how much more a check can catch is the question.

3. **R21 and R34, read inside direction.**
   - Where: R21 ("Threads are not kept in the client repo. `/archive-thread` writes each one to the private direction repo") and R34 (the same for analyses).
   - Observed: read in direction, each says that direction keeps no threads and that every thread is written to direction. A reader resolves this by intent, because the rule names direction as where threads go; an agent applying the rule word by word in direction could not.
   - Proposed: a clause that makes the intent explicit, or nothing, depending on the operator's ruling.
   - Status: fixed: R21 and R34 now name direction as the one client repo that keeps threads and analyses ("not in any other client repo").

4. **Markdown data at the root.**
   - Where: R3 ("No other document sits at the root"); the README's layout ("Everything else at the root is code or data").
   - Observed: direction's root holds three Markdown files that are data other repos and skills read and write by path (`direction.md`, `MANIFEST.md`, `repo-manifest.md`). The README allows data at the root and R3 forbids documents there, so it is unclear which applies to a Markdown data file.
   - Status: fixed: R38 lets a repo list its departures from a rule in `AGENTS.md`, under `## Exceptions to repo-template`; the check reads the R3 bullets as documents allowed at the root.
