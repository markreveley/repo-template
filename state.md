---
type: handoff
updated: 2026-12-16
---

# State

> What is true now, and nothing else: no history (git has it) and no next steps (`next.md`). `/end` rewrites this file (R30).

## Now

- The rules are R1 to R49; R12, R13, R14, R18 and R22 are retired. The README's check table is the output of `bin/check_layout.py --list-checks`.
- Starting files and folder rules live in `template/`; repo-template's own `README.md`, `AGENTS.md`, `state.md`, `next.md` and `md/` are at the root.
- OpenSpec is the form for what a repo's code does and its planned changes, in any repo that has code it runs (R42 to R49; D5 in [`md/governance/ARCHITECTURE.md`](md/governance/ARCHITECTURE.md)). `template/openspec/` holds its rules and starting config, which `--init` does not copy. The check reads `openspec/` only where a repo has one.
- `bin/check_layout.py`, `bin/client_sync.py` and `bin/check_test_links.py` are the tools (Python, standard library only). Only the last has a spec, [test-links](openspec/specs/test-links/spec.md).
- That a change leaves every spec true (R49) is checked by no script, only by the agent that makes the change and by `/end`.
- Every scenario has an ID label (R48), and the check reports one without, in an open change too. The labels' form is the one proposed in OpenSpec's pull request 1979, which was open and in no release when last read; the installed `openspec` takes a label as part of the heading's name. The tests pass, and `bin/check_layout.py` passes on this repo.
- The skills that run them, `/check-layout` and `/client-sync`, are kept outside this repo; `/start` runs `/check-layout` on every repo it opens.
- repo-template names no client repo. Which clients are synced and when they were last checked is recorded in the archive repo's repo manifest, not here.
- Links run one way (R40, R41): no client repo's tracked file links into its archive repo, and the archive repo keeps each decision's and plan's attribution. `bin/check_layout.py` reports any such link, reading the archive repo from `AGENTS.md`, or from `LOCAL.md` when `AGENTS.md` says it is named there; it also reports a decision status line still in the old form. Decisions D1, D2 and D4 in [`md/governance/ARCHITECTURE.md`](md/governance/ARCHITECTURE.md) record why. The [one-way-links plan](md/plans/2026-12-01-one-way-links/one-way-links.md) is not done: artifact-dev-digest and beatcode-lean still link into their archive repo.
- The [one-standard plan](md/plans/2026-12-03-one-standard/one-standard.md) is proposed: four small fixes (S1 to S4) not yet made, and nine decisions waiting on the operator's rulings (D6 is dropped).
- The [decisions-in-the-record plan](md/plans/2026-12-04-decisions-in-the-record/decisions-in-the-record.md) is proposed: a decision in a plan or `ARCHITECTURE.md` would become a pointer to its node in the repo's own record, with no numbers. It changes R25 to R27 and R35, and rests on socrates' plan 0008.
- `client_sync.py --init --archive=<owner>/<repo>` (or `--archive=LOCAL.md`) fills a new repo's archive line (R39); without it, `/check-layout` reports the line missing.
- git: everything committed and pushed to `main`.

## Environment facts

- Python 3.9 or later, standard library only. `client_sync.py` needs repo-template's full git history to diff from a client repo's synced commit; a shallow clone fails with "has no commit".
- repo-template is public, so a cloud session can always read it, and the folder READMEs in client repos can link to it.
