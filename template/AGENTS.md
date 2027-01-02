# <repo>: working rules

Rules for any agent (Claude Code, Codex, Gemini and others) and for people. The rules every repo shares are in [repo-template's README](https://github.com/markreveley/repo-template#the-rules); this file adds the repo's own. `CLAUDE.md` imports this file and adds nothing. It holds only the rules in force, with their reasons: no state, no next steps and no history (repo-template R32).

## Read first

1. `README.md`: what the repo is and the table of what is where.
2. `state.md` (what is true now): where the last thread stopped. `/start` reads it; `/end` rewrites it. What to work on comes from the operator's matters, which `/start` reads, and then from the open issues in `md/issues/`, not from reading other documents. The repo keeps no list of next steps (repo-template R30).
3. The governing documents in `md/governance/`, if the repo has any: `ARCHITECTURE.md` before changing how the parts fit or choosing a method, tool or library, `POLICY.md` before any change (its rules are numbered so you can cite them), `SCHEMA.md` before writing data the repo holds, `PROCEDURE.md` before running one of its methods.

## Where things are

- `<code or data folders>`: <one line each>.
- <If the repo has code it runs:> `openspec/`: what the software does (`openspec/specs/<capability>/spec.md`) and each planned change to it (`openspec/changes/<name>/`), kept as repo-template R42 to R49 say. Read a capability's spec before changing what it does. Work that changes behavior corrects every scenario it makes untrue, in any spec, in the same piece of work; a test's expected result is never edited without looking at its scenario (repo-template R49). Run `openspec validate --all --strict` before pushing a change there.
- `md/`: every other document about the repo. `md/README.md` lists the folders; each folder's README says what is in it here and links to repo-template's rules for it.
- `LOCAL.md` (git-ignored): names of private projects, local paths, and anything else that stays on one machine. This repo is <public|private>; <if public:> name no private project in any tracked file.

## Working

- Commit and push straight to `main`, without asking (repo-template R29). <Or the repo's exception, with its reason.>
- Before changing a contract (`SCHEMA.md`, a CLI, a file format), check who reads it: <downstream repos, CI>.
- Tests: `<command>`. Run them before pushing.
- Archive repo: <`owner/repo`, or named in `LOCAL.md` if this repo is public and its archive repo private> (repo-template R39). Threads are archived there with `/archive-thread`, not kept in this repo (repo-template R21).
- An analysis (findings and recommendations) is written in the archive repo, not in this repo, and names the commit it read here (repo-template R34). Plans, issues, audits and test reports stay here.
- No tracked file here links into the archive repo; it links here (repo-template R40). The analysis, thread and ratified statements behind a decision, plan or change are listed there, and the agent that writes one adds its entry there (repo-template R41).

## This repo's own rules

- <rule, with its reason>

## Exceptions to repo-template

None. A departure from one of repo-template's rules is listed here, one bullet each, opening with the rule (`- R3: ...`), then what the repo does instead and why (repo-template R38).
