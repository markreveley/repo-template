---
type: handoff
updated: 2027-01-01
---

# State

> What is true now, and nothing else: no history (git has it) and no next steps (R30). `/end` rewrites this file (R30).

## Now

- The rules are R1 to R49; R12, R13, R14, R18 and R22 are retired. The README's check table is the output of `bin/check_layout.py --list-checks`.
- Starting files and folder rules live in `template/`; repo-template's own `README.md`, `AGENTS.md`, `state.md` and `md/` are at the root.
- No repo keeps a list of next steps (R30): a step one of the operator's matters needs is on the matter, and work that serves no matter is an issue in `md/issues/`, in the form `template/md/issues/README.md` sets, with a status line that says who it waits on. `template/` has no `next.md`, and the check reports one that is left, with the older pair, as one finding for the repo.
- repo-template keeps no `next.md` of its own. Work here that no matter needs is in six issues in [md/issues/](md/issues/README.md), four of which wait on the operator. None names a repo that follows repo-template.
- OpenSpec is the form for what a repo's code does and its planned changes, in any repo that has code it runs (R42 to R49; D5 in [`md/governance/ARCHITECTURE.md`](md/governance/ARCHITECTURE.md)). `template/openspec/` holds its rules and starting config, which `--init` does not copy. The check reads `openspec/` only where a repo has one.
- `bin/check_layout.py`, `bin/client_sync.py` and `bin/check_test_links.py` are the tools (Python, standard library only). The check has its spec, [layout-check](openspec/specs/layout-check/spec.md), and so has the last, [test-links](openspec/specs/test-links/spec.md); the sync has none. Four of layout-check's scenarios have no test (`grep -n "Test:\*\* none" openspec/specs/layout-check/spec.md`).
- That a change leaves every spec true (R49) is checked by no script, only by the agent that makes the change and by `/end`.
- Every scenario has an ID label (R48), and the check reports one without, in an open change too. The labels' form is the one proposed in OpenSpec's pull request 1979, which was open and in no release when last read; the installed `openspec` takes a label as part of the heading's name. The tests pass, and `bin/check_layout.py` passes on this repo.
- The skills that run them, `/check-layout` and `/client-sync`, are kept outside this repo; `/start` runs `/check-layout` on every repo it opens.
- repo-template names no client repo. Which commit a client is synced to is in its own `md/docs/repo-template-sync.md`.
- Links run one way (R40, R41): no client repo's tracked file links into its archive repo, and the archive repo keeps each decision's and plan's attribution. `bin/check_layout.py` reports any such link, reading the archive repo from `AGENTS.md`, or from `LOCAL.md` when `AGENTS.md` says it is named there; it also reports a decision status line still in the old form. Decisions D1, D2 and D4 in [`md/governance/ARCHITECTURE.md`](md/governance/ARCHITECTURE.md) record why. The [one-way-links plan](md/plans/2026-12-01-one-way-links/one-way-links.md) is not done: two client repos still link into their archive repo ([the issue](md/issues/2027-01-01-one-way-links-client-repos.md)).
- The [one-standard plan](md/plans/2026-12-03-one-standard/one-standard.md) is proposed: four small fixes (S1 to S4) not yet made, and nine decisions waiting on the operator's rulings (D6 is dropped).
- The [decisions-in-the-record plan](md/plans/2026-12-04-decisions-in-the-record/decisions-in-the-record.md) is proposed: a decision in a plan or `ARCHITECTURE.md` would become a pointer to its node in the repo's own record, with no numbers. It changes R25 to R27 and R35, and rests on a plan for the tool that keeps a repo's record.
- `client_sync.py --init --archive=<owner>/<repo>` (or `--archive=LOCAL.md`) fills a new repo's archive line (R39); without it, `/check-layout` reports the line missing.
- git: everything committed and pushed to `main`.

## Environment facts

- Python 3.9 or later, standard library only. `client_sync.py` needs repo-template's full git history to diff from a client repo's synced commit; a shallow clone fails with "has no commit".
- repo-template is public, so a cloud session can always read it, and the folder READMEs in client repos can link to it.
