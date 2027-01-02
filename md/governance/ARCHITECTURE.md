# repo-template: architecture

> Status: built · 2027-01-01 · describes what is built, except D1 to D4 while the one-way-links plan's client step runs

## 1. Thesis

repo-template is a contract and the tools that hold client repos to it: the rules in the README, the starting files in `template/`, a check that reports where a client repo departs from the rules, and a sync that shows a client repo what changed since it last took the rules up.

## 2. Parts

- `README.md`: the layout and the numbered rules (R1 to R49), and the table of what the check enforces.
- `template/`: the files a new client repo starts from, the rules for each `md/` folder, the forms of the governing documents, and the rules for `openspec/`.
- `bin/check_layout.py`: the check, one entry in `CHECKS` per line of the README's table.
- `bin/client_sync.py`: the sync record, `--init`, `--migrate`, and the report of what changed since a client repo's last sync.
- `tests/test_tools.py`: tests of both tools, in throwaway repos.

## 3. Flow

A client repo starts from `template/` (`client_sync.py --init`). The check reads the client repo's files and reports each departure with the rule it breaks. When the rules or `template/` change here, `client_sync.py` shows the client repo the diff since its recorded commit; once it is taken up, the record moves to the new commit.

## 4. Boundaries and invariants

- repo-template names no client repo and no archive repo (R23, R39); which clients exist is the archive repo's record.
- The tools use Python's standard library only, and read a client repo without changing it, except `--init`, `--migrate` and `--mark`.
- Every check cites a rule, and the README's table is the check's own list; a test keeps them equal.

## 5. Decisions

### D1. Links run one way

*accepted · 2026-12-01*

No tracked file in a client repo links into its archive repo; the archive repo links to the client's decisions and plans. This holds for every client repo, public or private (R40). The alternative, attribution links inside each client repo, named a private archive repo in every link of a public repo, which R23 and R39 mean to keep private, and R39's `LOCAL.md` option could not hide a name every link repeated. From the one-way-links plan, D1.

### D2. The archive repo keeps the attribution

*accepted · 2026-12-01*

For each client repo, the archive repo lists the repo's decisions (`D<n>`, title, a link to the decision in the repo) and plans, each with the analysis, the thread and the ratified statements behind it (R41). Where in the archive repo is the archive repo's own schema, so repo-template does not fix a format another repo owns. From the one-way-links plan, D2.

### D4. History is not rewritten

*accepted · 2026-12-01*

Links already in a repo's git history stay there; R40 applies to tracked files from the date it was accepted. Rewriting history would break every clone and every commit link for no gain in what the repos say now. From the one-way-links plan, D4.

### D5. Specs and changes are kept in OpenSpec

*accepted · 2026-12-16*

A client repo with code it runs keeps what that code does, and each planned change to that, in OpenSpec's own layout at the root (R42 to R49). The code decides this, not what the repo is for: a repo often starts as documents or a record and gathers scripts as its systems are automated, and a rule that asked what the product is would leave those scripts with no description and no link to a test. The cost is that a repo with one script has a spec to keep. Before this, a description of behavior went in `md/docs/` and planned work in `md/plans/`, so nothing tied a behavior to the reason for it or to the test that checks it. OpenSpec was chosen because it keeps one living spec per capability beside the changes to it, which suits software that already exists, and works with any agent. GitHub Spec Kit is heavier, with a spec, a plan and tasks for each feature, Kiro needs its own editor, and BMAD prescribes a process of many roles. A format of our own would be a tool built where one exists (R33). Keeping the folder under `md/` was the other option for its place; the tool expects it at the root. repo-template adds only what OpenSpec leaves open: the `Test:` line, where decisions end up, the step or the issue that names a change (R45), and how a repo that already has software takes it up.
