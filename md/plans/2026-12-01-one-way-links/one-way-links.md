# One-way links: the archive repo points at its clients, never back

> Status: accepted · 2026-12-01 · from the operator's ruling in a thread kept in the archive repo

A client repo's tracked files link into its archive repo today: each `ARCHITECTURE.md` decision links its analysis, thread and claims (R35); a plan links its analysis (R34); `md/README.md` links the repo's section of the archive's manifest (R34); and an operator question in `next.md` may link the analysis that answers it. In a public repo with a private archive, those links name the archive, which R23 and R39 mean to keep private, and R39's `LOCAL.md` option cannot hide a name that every link repeats.

## Decisions

- **D1. Links run one way.** No tracked file in a client repo links into its archive repo. The archive links to the client's decisions and plans. This holds for every client repo, public or private. *accepted · 2026-12-01*
- **D2. The archive repo keeps the attribution.** For each client repo it lists the repo's decisions (`D<n>`, title, a link to the decision in the repo) and plans, each with the analysis, the thread and the claims behind it. Where in the archive is the archive's own schema. *accepted · 2026-12-01*
- **D3. An operator question's analysis is linked from the archive's repo manifest.** The question stays an `(operator)` step in the repo's `next.md`; `/update-next` links its analysis in the repo's Next cell in the archive. *accepted · 2026-12-01*
- **D4. History is not rewritten.** Links already in a repo's git history stay there; the change applies to tracked files from now on. *accepted · 2026-12-01*

With D1, R39's `LOCAL.md` option works as meant: a public repo names its archive nowhere, and a private repo names it in `AGENTS.md` as a name, not a link.

## Steps

1. **The archive first.** In each archive repo, build the attribution lists (D2) from the links its clients hold today, before any is removed.
2. **The rules.** In this repo:
   - R35: the status line becomes `*<status> · YYYY-MM-DD*`.
   - R34: the plan no longer links its analysis, and `md/README.md` no longer links the archive's manifest; the analysis's entry in the archive names the plan instead.
   - A new rule states D1 and D2; R30 states D3.
   - The forms change to match: `template/md/governance/ARCHITECTURE.md`, `template/md/plans/README.md` (its status line loses `from [<analysis>]`), `template/md/README.md`, and every other `template/` file that tells a repo to link into the archive.
   - `bin/check_layout.py`: the status-line pattern, and a check that no tracked Markdown file links into the repo's archive repo when `AGENTS.md` names one. Tests for both.
3. **The clients.** In each client repo: remove the links into the archive from tracked files, `/client-sync` to the new rules, and `/check-layout` until it passes. A repo whose own rules require such a link changes that rule too.
4. **The skills.** The skills that write these links (thread archiving, `/update-next`) write them into the archive instead.

## Waits on

Nothing: the operator accepted D1 to D4.
