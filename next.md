---
type: handoff
updated: 2026-12-16
---

# Next

> The ordered list of what's next, and nothing else. What is true now is in `state.md`. Change this file with `/update-next` (R30). A step names an analysis in the archive repo at most in words, never by link (R40).

1. **(operator)** Say how far the layout check should go to find history in `AGENTS.md`. It finds dates and session ids today, and misses history written without one, such as "before X was merged". Either leave it there, or have it also flag a list of such phrases, which will sometimes flag a rule that is fine.
2. **(agent)** Do what the operator decided in step 1, and close item 2 of [the issue on rules unclear for an archive repo](md/issues/2026-11-30-rules-unclear-for-an-archive-repo.md). Its other items are fixed.
3. **(agent)** Finish the client repos step of the [one-way-links plan](md/plans/2026-12-01-one-way-links/one-way-links.md): take out the links into the archive repo in artifact-dev-digest and beatcode-lean (R40), then set the plan done.
4. **(agent)** Make the small fixes S1 to S4 of the [one-standard plan](md/plans/2026-12-03-one-standard/one-standard.md): `DOCTRINE.md` in `template/AGENTS.md`'s reading list, the licence line, the `tested/` README's opening, and `.env*` and `.DS_Store` in `template/.gitignore`.
5. **(operator)** Rule on the [decisions-in-the-record plan](md/plans/2026-12-04-decisions-in-the-record/decisions-in-the-record.md): a decision in a plan or `ARCHITECTURE.md` becomes a pointer to its node in the repo's own record, with no decision numbers. It rests on socrates' plan 0008, which socrates' `next.md` asks you to rule on in the same sitting.
6. **(operator)** Rule on decisions D1 to D10 of the [one-standard plan](md/plans/2026-12-03-one-standard/one-standard.md): accept, change or drop each. D8 (`md/` to `docs/` and lowercase names) is the one that touches every client repo. D6 is answered: dropped, in the decisions-in-the-record plan's D3.
7. **(operator)** Decide whether a link pins a commit, as a rule for every client repo. The convention today, not written anywhere: pin a link to a commit (`…/blob/<commit>/<path>?plain=1#L<n>`) when the text around it describes or quotes what is there, as audits, reviews, issues, analyses and attribution entries do; link the current file when the text only says where something lives, as READMEs, `next.md` and plans do. A pinned link shows what the writer saw, and later changes do not reach it. The operator agrees with the convention as stated. Options: write it as a rule in the README with a check, reaching every client repo through `/client-sync`; or leave it unwritten until it can be ratified as a statement in socrates' record (socrates' plan `ratified-in-threads`).
8. **(operator)** Say whether ID labels on scenarios (R48) stay optional, or every new spec must have them, and whether a client repo that already has many scenarios adds them all at once or one spec at a time. Their form follows a proposal OpenSpec has not released: check first whether it has changed.
