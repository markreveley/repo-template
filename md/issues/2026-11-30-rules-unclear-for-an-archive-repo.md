# Rules that are unclear or contradict each other when an archive repo is made a client repo

> Status: open · waits on the operator

Item 2 is the one still open, and it waits on a ruling. The others are fixed.

| checked | at commit | rechecked | reported |
|---|---|---|---|
| the README's rules and `template/`, read against an archive repo's rules file and root | `74b35bf` | not yet | here only |

Found while working out how to make the operator's archive repo a client repo. The operator asked for the contradictions and gaps to be fixed in repo-template.

1. **Which rules go in `AGENTS.md` and which in `POLICY.md`.**
   - Where: README R4 ("Rules live in `AGENTS.md`") and R32; R10; `template/md/governance/POLICY.md` ("The rules in force"); `template/AGENTS.md`, "Read first" item 3 and "This repo's own rules".
   - Expected: one line that says which rules belong in each, so every repo splits the same way.
   - Observed: both files are described as holding the repo's rules. Nothing says when a rule belongs in `POLICY.md` instead of `AGENTS.md`, so a repo can keep all of its policy in `AGENTS.md` (the archive repo's 221-line `agents.md` did) and still follow R4 and R32.
   - Proposed: `AGENTS.md` holds how to work in the repo (what to read first, where things are, committing, tests, the repo's own working rules); numbered rules about what the repo holds go in `POLICY.md`, formats in `SCHEMA.md`, and methods in `PROCEDURE.md`. The operator agreed to this split for the archive repo.
   - Status: fixed: R4 now says what `AGENTS.md` holds and sends numbered rules, formats and methods to `POLICY.md`, `SCHEMA.md` and `PROCEDURE.md`.

2. **No history in `AGENTS.md` is checked only for dates.**
   - Where: R32; `bin/check_layout.py`, the date check.
   - Expected: no history in `AGENTS.md` at all. The operator's reason: it adds to every agent's context for no gain.
   - Observed: the check finds dates and session ids, but not history written without a date ("before X was merged", "older days keep their form"). The archive repo's file also escaped the check entirely because it was named `agents.md`, which the check reports only as a loose document.
   - Status: open. The rule is clear; how much more a check can catch is the question.
   - To rule on: how far the check should go to find history in `AGENTS.md`. Either leave it at dates and session ids, or have it also flag a list of phrases such as "before X was merged", which will sometimes flag a rule that is fine.
   - Then: an agent does what was ruled, and closes this issue.

3. **R21 and R34, read inside the archive repo.**
   - Where: R21 ("Threads are not kept in the client repo. `/archive-thread` writes each one to the private <archive> repo") and R34 (the same for analyses).
   - Observed: read in the archive repo, each said that it keeps no threads and that every thread is written to it. A reader resolves this by intent, because the rule names that repo as where threads go; an agent applying the rule word by word there could not.
   - Proposed: a clause that makes the intent explicit, or nothing, depending on the operator's ruling.
   - Status: fixed: R21 and R34 say threads and analyses are kept in the archive repo, which R39 has each client name; an archive repo keeps its own.

4. **Markdown data at the root.**
   - Where: R3 ("No other document sits at the root"); the README's layout ("Everything else at the root is code or data").
   - Observed: the archive repo's root holds three Markdown files that are data other repos and skills read and write by path (its weekly direction, its manifest and its repo manifest). The README allows data at the root and R3 forbids documents there, so it is unclear which applies to a Markdown data file.
   - Status: fixed: R38 lets a repo list its departures from a rule in `AGENTS.md`, under `## Exceptions to repo-template`; the check reads the R3 bullets as documents allowed at the root.

5. **repo-template named a client repo.**
   - Where: R18, R21, R30, R34, R35, `template/` (`AGENTS.md`, `next.md`, the `md/` READMEs and governance forms) and both tools named the operator's archive repo, and linked to it.
   - Expected: repo-template is public and client-agnostic; each client declares what is particular to it.
   - Status: fixed: the rules say "the archive repo", and R39 has each client name its own in `AGENTS.md` (or in `LOCAL.md`, for a public repo with a private archive). The check reads the line.
