# One-way links: the archive repo points at its clients, never back

> Status: in progress · 2026-12-06

A client repo's tracked files link into its archive repo today: each `ARCHITECTURE.md` decision links its analysis, thread and claims (R35); a plan links its analysis (R34); `md/README.md` links the repo's section of the archive's manifest (R34); and an operator question in `next.md` may link the analysis that answers it. In a public repo with a private archive, those links name the archive, which R23 and R39 mean to keep private, and R39's `LOCAL.md` option cannot hide a name that every link repeats.

## Decisions

The operator accepted all four and has since dropped D3; the other three are in [`ARCHITECTURE.md`](../../governance/ARCHITECTURE.md) under the same numbers (R27).

- **D1. Links run one way.** ARCHITECTURE D1; rule R40.
- **D2. The archive repo keeps the attribution.** ARCHITECTURE D2; rule R41.
- **D3. An operator question's analysis is linked from the archive's repo manifest.** *Dropped by the operator, 2026-12-15:* the manifest links each repo's `next.md` and copies no step, so it has no cell for the link (rule R30).
- **D4. History is not rewritten.** ARCHITECTURE D4; rule R41.

With D1, R39's `LOCAL.md` option works as meant: a public repo names its archive nowhere, and a private repo names it in `AGENTS.md` as a name, not a link.

## Steps

Three of four are done: the archive repo's attribution lists, the rules (R30, R34, R35, R40, R41) with the `template/` forms and the check, and the skills. The client repos step is open: artifact-dev-digest and beatcode-lean still link into their archive repo.
