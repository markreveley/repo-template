# One-way links: the archive repo points at its clients, never back

> Status: in progress · 2026-12-01

A client repo's tracked files link into its archive repo today: each `ARCHITECTURE.md` decision links its analysis, thread and claims (R35); a plan links its analysis (R34); `md/README.md` links the repo's section of the archive's manifest (R34); and an operator question in `next.md` may link the analysis that answers it. In a public repo with a private archive, those links name the archive, which R23 and R39 mean to keep private, and R39's `LOCAL.md` option cannot hide a name that every link repeats.

## Decisions

The operator accepted all four; they are [`ARCHITECTURE.md`](../../governance/ARCHITECTURE.md) D1 to D4 (R27).

- **D1. Links run one way.** ARCHITECTURE D1; rule R40.
- **D2. The archive repo keeps the attribution.** ARCHITECTURE D2; rule R41.
- **D3. An operator question's analysis is linked from the archive's repo manifest.** ARCHITECTURE D3; rule R30.
- **D4. History is not rewritten.** ARCHITECTURE D4; rule R41.

With D1, R39's `LOCAL.md` option works as meant: a public repo names its archive nowhere, and a private repo names it in `AGENTS.md` as a name, not a link.

## Steps

Steps 1 (the archive repo's attribution lists), 2 (the rules R30, R34, R35, R40 and R41, the `template/` forms, and the check) and 4 (the skills) are done.

3. **The clients.** In each client repo: remove the links into the archive from tracked files, `/client-sync` to the new rules, and `/check-layout` until it passes. A repo whose own rules require such a link changes that rule too. Two clients are left; the archive repo's `next.md` tracks them.

## Waits on

The operator: one client's change is a pull request to merge, and another needs a session with push access to it.
