# repo-template: working rules

Rules for any agent and for people working on repo-template itself. repo-template is also a client repo of its own rules (README, "The rules"). `CLAUDE.md` imports this file and adds nothing.

## Read first

1. `README.md`: the layout, the rules (R1 to R49) and the check. It is the contract every client repo follows.
2. `state.md` (what is true now). What to work on comes from the operator's matters, which `/start` reads, and then from the open issues in `md/issues/`: the repo keeps no list of next steps (R30).
3. `template/`: the files a new client repo starts from (`README.md`, `AGENTS.md`, `CLAUDE.md`, `state.md`, `.gitignore`), the rules for each `md/` folder (`template/md/<folder>/README.md`), the forms of the five governing documents, and the rules for `_scheduled/` and `openspec/`. These are what client repos read and copy; repo-template's own files are at the root and in `md/`.

## Where things are

- `bin/check_layout.py`: the check. Each check is an entry in `CHECKS`, with its rule and its line in the README's table.
- `bin/client_sync.py`: the sync record, `--init`, `--migrate`, and the report of what changed since a client repo's last sync.
- `bin/check_test_links.py`: follows the ID labels between scenarios and tests (R48). `check_layout.py` runs it too.
- `tests/`: tests of the tools, in throwaway repos. `python3 -m unittest discover tests`. A test of a scenario in `openspec/specs/` cites its ID label.
- `openspec/`: what the tools in `bin/` do (`openspec/specs/<capability>/spec.md`) and each planned change to them, kept as R42 to R49 say. `test-links` and `layout-check` have specs; the sync gets its own when a change next touches what it does (R47). Run `openspec validate --all --strict` before pushing a change there. The rules themselves are not code: the README is where they are stated.
- `md/`: repo-template's own documents: its plans and issues. The layout survey behind the rules is an analysis, so it is in the archive repo (R34).

## Working

- Commit and push straight to `main`, without asking (R29).
- Archive repo: named in `LOCAL.md`. This repo is public and names no client (R23, R39); its threads and analyses go to the archive repo, as every client's do.
- Run the tests and `bin/check_layout.py` before pushing.
- A change to `template/` or the README's rules reaches every client repo through `/client-sync`, which shows it as a diff to take up. Keep those files free of anything that is about repo-template alone, and don't make whitespace-only edits to them.
- A new or changed check changes the README's table: paste `bin/check_layout.py --list-checks` between the `checks:start` and `checks:end` markers. The tests fail until the two match.
- "Client repo" means a repo laid out from this one. Use the term only in text that is about repo-template (the README, `bin/`). Text in `template/` that a client repo copies or reads says "the repo", meaning that client repo.
- Separate claims go in bullets, not prose (operator preference).
