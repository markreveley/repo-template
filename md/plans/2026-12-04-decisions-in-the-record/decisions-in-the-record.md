# Decisions in the record: documents point, they don't restate

> Status: proposed · 2026-12-04

A decision in a client repo is written today as a numbered paragraph in a plan (`D12`), moved to `ARCHITECTURE.md` under that file's next number once accepted (R25 to R27), and, in a repo whose decisions are recorded, also exists as a statement in a socrates record (`claim:…-act-10`). That is two ids for one thing, and two texts that can drift apart and have to be reconciled. This plan makes the record the one place a decision lives, and every document a view of it. It rests on socrates' plan 0008, which makes each repo keep its own record (its D2).

## Decisions

All proposed; D1 and D4 are the operator's proposals, D3 his ruling.

- **D1. A decision in a document is a pointer to its node.** *The operator, 2026-12-04: "Plan 0007 D12 should be a pointer to the DAG proposal, and it could verbatim restate it for ease of reading, but it should not be any sort of standalone information that needs to be reconciled and processed later … we can't have duplication across documents and DAG."* A plan or `ARCHITECTURE.md` names each decision by its claim id and may quote the statement word for word; it holds no decision text of its own. The reasons behind a decision are the statements its node rests on, in the record, not prose around the pointer.
- **D2. No decision numbers.** A decision is cited by its claim id everywhere, inside its own document too. R25 and R26 go. R27 becomes: `ARCHITECTURE.md` lists the accepted decisions about how the repo is built, as pointers, and could be generated from the record. A decision is in it once the operator accepts it, built or not (R27 today; it does not wait for a plan to run). R35's status line comes from the node: proposed, ratified, replaced.
- **D3. The one-standard plan's D6 is dropped.** *The operator, 2026-12-04: "If you're adding it and it's the 34th decision in architecture, then it becomes D34."* Keeping a plan's number when a decision moves is not wanted, and under D2 there is no number to keep.
- **D4. A plan points into its own repo.** *The operator, 2026-12-04: "whatever the primary location is for decision nodes written in Socrates should be pointed to by plans within the same repo."* A repo whose decisions are recorded keeps its own record (`socrates.json` and `dag/`, socrates' plan 0008, D2), so a plan's pointer is a link inside the repo, and R40 (no link into the archive repo) is never in question. A decision recorded elsewhere (Mark's journal, in the archive repo) is named by its id as text.

## Open questions

- **R41.** The archive repo keeps each decision's attribution (its analysis, thread and claims). A node already carries its sources. Whether the attribution documents shrink to the analyses and threads, or stay as they are, follows from D1.
- **Repos with numbered decisions today** (stratta's `ARCHITECTURE.md` holds D1 to D10). Options: render them into the repo's record as proposals for the operator to accept, then replace the paragraphs with pointers; or leave them until each is next changed.

## Steps

1. **(operator)** Rule on D1, D2 and D4, and on the open questions.
2. **(agent)** Write the accepted rules into the README (R25 to R27, R35, R36), `template/md/plans/README.md`, `template/md/governance/ARCHITECTURE.md`, and `bin/check_layout.py` with its table and tests.
3. **(agent)** Bring each repo to the rules through `/client-sync`, socrates first (socrates' plan 0008, step 2).
