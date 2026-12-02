---
type: handoff
updated: 2026-12-01
---

# State

> What is true now, and nothing else: no history (git has it) and no next steps (`next.md`). `/end` rewrites this file (R30).

## Now

- The rules are R1 to R39; R12, R13, R14, R18 and R22 are retired. The README's check table is the output of `bin/check_layout.py --list-checks`.
- Starting files and folder rules live in `template/`; repo-template's own `README.md`, `AGENTS.md`, `state.md`, `next.md` and `md/` are at the root.
- `bin/check_layout.py` and `bin/client_sync.py` are the tools (Python, standard library only). The tests pass, and `bin/check_layout.py` passes on this repo.
- The skills that run them, `/check-layout` and `/client-sync`, are kept outside this repo; `/start` runs `/check-layout` on every repo it opens.
- repo-template names no client repo. Which clients are synced and when they were last checked is recorded in the archive repo's repo manifest, not here.
- The one-way-links plan ([`md/plans/2026-12-01-one-way-links/`](md/plans/2026-12-01-one-way-links/one-way-links.md)) is accepted and not yet carried out: R34 and R35 still have a client repo link into its archive repo, and the check still requires R35's `claims:` field. `next.md` step 1 carries it out.
- `client_sync.py --init --archive=<owner>/<repo>` (or `--archive=LOCAL.md`) fills a new repo's archive line (R39); without it, `/check-layout` reports the line missing.
- git: everything committed and pushed to `main`.

## Environment facts

- Python 3.9 or later, standard library only. `client_sync.py` needs repo-template's full git history to diff from a client repo's synced commit; a shallow clone fails with "has no commit".
- repo-template is public, so a cloud session can always read it, and the folder READMEs in client repos can link to it.
