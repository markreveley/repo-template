# repo-template

How a client repo is laid out and the rules it follows. A *client repo* is any repo laid out from this one, including this one. Each client repo has an *archive repo*, one of the client repos: the repo where its threads, its analyses and the ratified statements behind its decisions are kept. The operator's list of his repos is kept in one place, which the archive repo's `AGENTS.md` names. So are his *matters*: each is one thing he is working to finish, with its steps in order, his and an agent's, and the order of the matters is his priority. No repo keeps a list of next steps (R30). Links run one way: the archive repo links to the client repo, never the reverse (R40). The repo names its archive repo in `AGENTS.md` (R39); an archive repo is its own. `template/` holds the files a new client repo starts from and the rules for each `md/` folder; `bin/check_layout.py` reports where a client repo departs from the rules, and `bin/client_sync.py` shows what changed here since a client repo last synced.

In an agent session with the skills that run these tools, `/check-layout` runs the check and `/client-sync` runs the sync. Both use a local clone of this repo at `~/dev/repos/repo-template` when there is one, and clone it otherwise.

## The layout

Every client repo has this layout. In the listing, "the repo" means that client repo.

```
README.md           what the repo is, how to use it, and a table of what is where
AGENTS.md           working rules for any agent (Claude Code, Codex, Gemini) and for people
CLAUDE.md           imports AGENTS.md; nothing of its own
state.md            what is true now; /end rewrites it
LICENSE             MIT
LOCAL.md            git-ignored notes that stay on one machine (private names, local paths)
md/                 the repo's documents, in six folders that always exist (md/README.md)
  governance/       the documents that govern the repo, when it has any: ARCHITECTURE, POLICY, SCHEMA, PROCEDURE, DOCTRINE
  docs/             how to use and work on what the repo holds; repo-template-sync.md records the last sync
  plans/            what will be done, in what order, and what it waits on
  issues/           dated findings against something, and work to be done that serves no matter (R30)
  audits/           dated readings of the repo against what it claims to be
  tested/           one report per run of something only a run can check
bin/                scripts, when the repo has any
_scheduled/         definitions of the repo's scheduled tasks, one file each, when the repo has any
evals/              evals of the code or of its subject matter, when the repo has any
openspec/           what the software does (specs/) and each planned change to it (changes/), when the repo has code it runs
```

Everything else at the root is code or data: source folders, a `dag/`, a `tests/`, a build config.

## The rules

Each rule is one claim. Rules are numbered so the check and other documents cite them (`R6`). A number is never reused: a retired rule keeps its number as `R7. Retired YYYY-MM-DD: <why>.`

### Root

- **R1.** `README.md`, `AGENTS.md`, `CLAUDE.md` and `state.md` exist at the root.
- **R2.** `LICENSE` (or `LICENSE.md`), `CHANGELOG.md` and `LOCAL.md` may also sit at the root. `LOCAL.md` is git-ignored.
- **R3.** No other document sits at the root. A governing document goes in `md/governance/`, a spec or a change to the software in `openspec/` (R42), and any other document under `md/`.
- **R4.** `CLAUDE.md` imports `AGENTS.md` and adds nothing. `AGENTS.md` holds how to work in the repo: what to read first, where things are, committing and testing, and the repo's own working rules. Numbered rules about what the repo holds go in `POLICY.md`, formats in `SCHEMA.md` and methods in `PROCEDURE.md` (R10); `AGENTS.md` points to them. Every agent and every person reads one short file first, and the rest only when their work needs it.
- **R32.** `AGENTS.md` holds only the rules in force, each with its reason where it isn't obvious. It keeps no state (`state.md` has that), no next steps (R30) and no history: no dates, no "decided by" lines, no retired rules. When and why a rule changed is in git: the commit that changed it says why and links the thread.

### md/

- **R5.** `md/` has six default folders: `governance/`, `docs/`, `plans/`, `issues/`, `audits/` and `tested/`. All six exist, even when empty, so a new document has an obvious place.
- **R6.** Every folder directly in `md/` contains a `README.md`.
- **R7.** `md/README.md` and each default folder's README say what that folder holds in this repo, and link to repo-template's rules for it (`template/md/<folder>/README.md`), which say what belongs there, what does not, how files are named, and their form.
- **R8.** A client repo may add folders to `md/` (`glossary/` is in use elsewhere). An added folder has a README that says what belongs there and how files are named, and a row in `md/README.md`'s table.
- **R9.** No document sits directly in `md/` except `md/README.md`.

### Governing documents

- **R10.** A governing document is one of `ARCHITECTURE.md`, `POLICY.md`, `SCHEMA.md`, `PROCEDURE.md` and `DOCTRINE.md`, in `md/governance/`. Each is optional, except as R37 says: the repo creates one the first time it has something to put in it, in the form of repo-template's `template/md/governance/<NAME>.md`.
- **R11.** `md/governance/` holds nothing else except its `README.md`.
- **R12.** Retired 2026-11-24: governing documents are optional (R10), so an unused one is not kept.

### Template text

- **R13.** Retired 2026-11-24: client repos no longer keep a pinned copy of the template's text; folder READMEs link to it (R7).
- **R14.** Retired 2026-11-24: as R13.
- **R31.** `md/docs/repo-template-sync.md` records the repo-template commit the repo last synced to, on a line `synced: <commit>`. `/client-sync` shows what changed here since that commit; once the changes are taken up, it moves the line to the new commit.

### Dates and status

- **R15.** Every document in `plans/`, `issues/`, `audits/` and `tested/` has its date in its name. The folder's rules give the pattern. Documents in `docs/` and `governance/` do not.
- **R16.** A plan, and a governing document, open with a status line, `> Status: <word> · YYYY-MM-DD`, updated whenever the document changes.
- **R17.** The rest of a document's header is set by its folder's rules.

### Handoff and threads

- **R18.** Retired 2026-11-29: analyses are not kept in the client repo (R34), so the rule for them is in the archive repo's schema.
- **R19.** An open question that work waits on is written with that work: as the operator's own step on the matter, above the step that waits on it, or in the issue that holds the work, whose status line then says it waits on him (R30). Any other open question goes in the plan it is about.
- **R20.** The handoff is `state.md`, and the matter the thread worked on (R30). `/start` reads them. `/end` rewrites `state.md`, with what the thread changed and learned, and leaves the matter true: the steps it finished checked off, the steps that follow added, and where it stands. Past events are deleted from `state.md`, not kept as history: git has them.
- **R21.** Threads are kept in the archive repo (R39), not in the repo they are about. `/archive-thread` writes each one to the archive repo, in an output folder in the day it started; `/end` calls it, and marks the thread as a dev thread when any code was written in it: any change to source that a repo builds, runs or tests, however small a part of the thread it was.
- **R22.** Retired 2026-11-24: merged into R20.
- **R34.** No analysis is kept in a client repo other than an archive repo, where analyses are its data, and `md/` has no `analysis/` folder. An analysis is dated findings and recommendations: a comparison of options, a reading of a source against the repo, the result of an experiment, a research report. It is written in the archive repo (R39), in the output folder of the thread that produced it, with its material (data, scripts, experiment code), and it names the commit of each repo it read. The archive repo's `SCHEMA.md` sets its form. The archive repo lists the repo's analyses, and records which of the repo's plans and decisions rests on each (R41); nothing here links to them (R40).
- **R30.** A repo keeps no list of its next steps: no `next.md`, and none under another name. What is to be done is written once, in one of two places:
  - A step that one of the operator's matters cannot be finished without is a step on that matter, in the place he keeps them. A matter's steps are done in order, each one thing for one person, the operator or an agent. When an agent needs the operator first, his part is its own step above, in words that say what he has to do or decide.
  - Work that serves no matter is an issue in `md/issues/`, whose status line says whether it waits on the operator or on an agent (`template/md/issues/README.md`). It becomes steps when a matter needs it.

  Work written in both is done in one and left open in the other. A list of a repo's issues shown anywhere else is a copy made from the files by a script, and is never edited. `state.md` holds only what is true now and the environment facts a fresh agent needs; it starts from, and keeps the form of, `template/state.md`. A `next.md`, `next-agents.md` or `next-operator.md` still at the root is left from before this rule: each step in it is moved to one of the two places, or dropped if it is done, and then the file is deleted.

- **R40.** No tracked file in the repo links into its archive repo, whether the repo is public or private: links run one way, from the archive repo to the repo. A public repo with a private archive repo would otherwise name it in every link, and a repo's documents would break when the archive repo reorganises.
- **R41.** The archive repo keeps the attribution the repo's files do not: for each of the repo's decisions, plans and changes (R44), and any other document that rests on an analysis, a link to it in the repo and the analysis, the thread and the ratified statements behind it. Where in the archive repo is the archive repo's own schema. The agent that writes a decision, plan or change here adds its entry there in the same piece of work. Links already in a repo's git history stay there; R40 applies to tracked files.

### Private names

- **R23.** A public client repo names no private project.
- **R24.** Names, stacks and quoted material from private repos go in the git-ignored `LOCAL.md`.

### Decisions

- **R25.** Plans and `ARCHITECTURE.md` number their decisions from `D1`.
- **R26.** A bare decision number (`D1`) is used only inside its own document. Elsewhere it is `ARCHITECTURE D1` or `<plan-slug> D1`.
- **R27.** A plan's decision moves to `ARCHITECTURE.md` under that file's next number as soon as the operator accepts it, built or not, and the plan links to it. A decision the operator has not accepted stays in its plan.
- **R35.** Each decision in `ARCHITECTURE.md` opens with one line giving its status and the date of that status: `*<proposed | accepted | built> · YYYY-MM-DD*`. The analysis, the thread and the ratified statements behind it are listed in the archive repo, which links to the decision (R40, R41). The ratified statements hold the operator's words, in the archive repo, where every decision of every kind is kept; the entry here is the record of the ones about how this repo is built, and its words summarise them. The file holds only the decisions in force. A decision that no longer holds is deleted, and one that holds in part is cut to the part that does; the decision that takes its place stands alone and does not name it. An agent that searches the file then finds nothing that is out of date, and git has the old text. A deleted decision's number is never used again: a new decision takes the number after the highest ever used, which git shows if that one was deleted.
- **R36.** `ARCHITECTURE.md` keeps every decision about how the repo's work is built, including the method, the toolchain and the libraries it depends on, because no other governing document keeps decisions.
- **R37.** A repo that builds code keeps `ARCHITECTURE.md`, with its sections 1 to 4 written: what the thing is, its parts, its flow, and its boundaries and invariants. A repo builds code when its root, or a folder directly in it, holds a build file: `mix.exs`, `package.json`, `pyproject.toml`, `setup.py`, `Cargo.toml`, `go.mod`, a Lake file, `Gemfile`, `pom.xml`, `build.gradle` or `CMakeLists.txt`. Every such repo has parts to describe, so an agent opening any of them finds the same five sections in the same place. The sections are short and link to the repo's longer documents rather than repeat them, so the two do not drift apart.
- **R38.** A repo may depart from a rule only by listing the departure in `AGENTS.md`, under `## Exceptions to repo-template`: one bullet each, opening with the rule (`- R3: ...`), then what the repo does instead and why. The check reads the names in backticks on the R3 bullets as documents allowed at the root; it does not check any other exception. A departure not listed there is a finding to fix.
- **R39.** `AGENTS.md` names the repo's archive repo, on a line in its Working section: ``- Archive repo: `<owner>/<repo>`.``, with "(this repo)" when the repo is its own archive. A public repo whose archive repo is private writes ``- Archive repo: named in `LOCAL.md`.`` instead and names it there, on a line ``Archive repo: `<owner>/<repo>` `` (R23). repo-template names no archive repo: each client declares its own.

### Specs and changes

- **R42.** Code a repo runs is covered by OpenSpec, from the first script on and whatever the repo is for. What the code does, and each planned change to that, is kept in `openspec/` at the root, in the layout [OpenSpec](https://github.com/Fission-AI/OpenSpec)'s command line reads: `openspec/specs/<capability>/spec.md` for what it does now, `openspec/changes/<name>/` for a change not yet finished, `openspec/changes/archive/` for the finished ones. It sits at the root because the tool looks for it there. One question decides what goes in it: does this change how the software behaves? Work that doesn't (research, a migration, a way of working) is a plan in `md/plans/`. "The software" in these rules means that code: an app, a tool, or a script that a person, a skill or a scheduled task runs. Only the code is covered. The repo's documents, records, rules and skill texts stay in their own places, and a repo with no code has no `openspec/`. A script kept only as a record, such as the material of an analysis in an archive repo, is not code the repo runs. How to set it up, and the form of a spec and a change, are in `template/openspec/README.md`.
- **R43.** A capability's spec is the only description of what that capability does. It opens with a Purpose that says why the capability exists; every requirement has at least one scenario; and every scenario has a line `- **Test:**` naming the file that checks it, or `none`, so what is untested can be listed. Every other document links to the spec and does not restate it: `md/docs/` says how to use and work on the software, `SCHEMA.md` gives its formats, and `ARCHITECTURE.md` says how it is built.
- **R44.** Work that changes how the software behaves starts as a change: `proposal.md` says why, its `specs/` say what will be true, `design.md` gives the decisions and `tasks.md` the work. The proposal and the scenarios are written when the work is first written down, as a step on a matter or as an issue (R30), the design and the tasks when the work starts. The change is archived in the same piece of work that finishes it, which moves its specs into `openspec/specs/`. Two things need no change: a fix that makes the software do what its spec already says, and a correction to a spec small enough to read in the commit. A change has no status line: whether it is open or finished is where its folder is. The archive is history; what is true now is only in `openspec/specs/`.
- **R45.** A step on a matter, or an issue, that carries out a change names the change in one line. The change says why, and its scenarios say what done means; a step or an issue that describes the work is a second copy that goes out of date. The steps of a matter give the order, because OpenSpec keeps none between changes.
- **R46.** A decision in a change's `design.md` that binds later work moves to `ARCHITECTURE.md` as soon as the operator accepts it, as a plan's does (R27). One that concerns that change alone stays in its `design.md` and is archived with it.
- **R47.** A repo whose code was written before it had `openspec/` writes a capability's spec the first time a change touches that capability, as part of that change, and not all its specs at once. The spec is written from what the operator says the software must do and what its tests show, never from the code alone, because the code may be wrong. The text elsewhere that the spec replaces is deleted in the same piece of work. A plan already under way in `md/plans/` finishes there; one not started becomes a change when it is taken up, if it changes behavior.
- **R48.** Every scenario has an ID label, in square brackets at the start of its heading (`#### Scenario: [AUTH-3.1] Wrong password`), from the change that first writes it, and the test that checks it cites the label in a comment (`# [AUTH-3.1]`). The `Test:` line says which file holds the test; the label says which test in it, and keeps the link when the scenario is reworded. A spec written before this rule gets its labels, all of them at once, in the next change that touches it. A label is used once in the repo and never given to another scenario. `bin/check_test_links.py` follows the links both ways, and the layout check runs it.
- **R49.** Work that changes how the software behaves leaves every spec true, not only the spec of the capability it is about. In the same piece of work:
  - Before it is finished, the specs are searched for what it made untrue (the thing it added, renamed, counted or removed), and each requirement and scenario found is corrected: in the change's `specs/`, or in the same commit when no change is needed (R44).
  - A test whose expected result has to be edited is the sign of one: the scenario that test checks, found by its label or by the `Test:` line that names the file, is corrected with it. Where the scenario still holds, the test was right and the software is wrong.
  - A spec is corrected from what the operator decided, never copied from what the code does. Where the two disagree and nothing says which is right, neither is changed and the operator is asked.

### Scheduled tasks

- **R28.** A client repo with scheduled tasks keeps one definition file per task in `_scheduled/`, in the structure `template/_scheduled/README.md` sets. The file is the source of truth; the scheduler's prompt only points at it.

### Pushing

- **R29.** The agent commits and pushes straight to `main`, without asking and with no PR, unless the repo's `AGENTS.md` says otherwise.

### Choosing tools

- **R33.** A tool that already exists is preferred to one built here. An agent proposes something bespoke, or proposes keeping it, only where it has shown a concrete, measurable advantage, and it says what was measured.

## Starting or aligning a client repo

A new repo:

1. Create the repo, clone it, and run `/client-sync` with `--init` (or `bin/client_sync.py --init --archive=<owner>/<repo> <repo>`, naming its archive repo, R39). It copies `template/` into the repo without overwriting anything, writes a README in each `md/` folder that links to its rules here, and writes `md/docs/repo-template-sync.md`.
2. Replace every `<placeholder>` in `README.md`, `AGENTS.md` and `state.md`.
3. If the repo has code it runs, set up `openspec/` as `template/openspec/README.md` says (R42). A repo that starts without code does this with its first script.
4. Run `/check-layout`.

An existing repo: run `/client-sync` with `--migrate`, which also strips pinned blocks left from before 2026-11-24, deletes governing documents left holding only a title, and removes an `md/analysis/` folder that holds only its README (one that holds analyses is reported, for moving to the archive repo; R34). Then run `/check-layout`, move or write what it names, and repoint links (`grep -rn "](old/path"`).

## Checking

```sh
bin/check_layout.py                      # this repo
bin/check_layout.py ~/dev/repos/<repo>
bin/check_layout.py --list-checks        # the table below
```

Exit 0 prints `layout ok`; exit 1 means at least one finding, each on its own line; exit 2 means the directory does not exist.

### What the check enforces

Each line is one check, with the rule it enforces. The table is `bin/check_layout.py --list-checks`; `tests/test_tools.py` fails if the two differ.

<!-- checks:start -->
| Check | Rule |
| --- | --- |
| `README.md`, `AGENTS.md` and `CLAUDE.md` exist at the root | R1 |
| `state.md` exists at the root; a repo still keeping State in `AGENTS.md` or `next.md` is told to move it | R1, R30 |
| No `next.md`, `next-agents.md` or `next-operator.md` is at the root; what is left of them is one finding, which says where the steps go | R30 |
| No other `.md` file sits at the root, except `LOCAL.md`, `LICENSE.md`, `CHANGELOG.md` and those `AGENTS.md` lists as exceptions to R3 | R3, R38 |
| `CLAUDE.md` has a line starting `@AGENTS.md` | R4 |
| `AGENTS.md` names the repo's archive repo, or says it is named in `LOCAL.md` | R39 |
| No tracked `.md` file links into the archive repo `AGENTS.md` names (or `LOCAL.md`, when `AGENTS.md` says it is named there), unless the repo is its own archive | R40 |
| `md/` exists, and so do its six default folders | R5 |
| `md/` has no `analysis/` folder | R34 |
| Every folder directly in `md/` has a `README.md` | R6 |
| `md/README.md` and each default folder's README link to repo-template's rules for that folder | R7 |
| No `.md` file sits directly in `md/` except `md/README.md` | R9 |
| `md/governance/` holds only `README.md` and the five governing documents | R11 |
| A repo with a build file at its root or in a folder directly in it (`mix.exs`, `package.json`, `pyproject.toml` and the like) has `md/governance/ARCHITECTURE.md` | R37 |
| `ARCHITECTURE.md` has sections `## 1.` to `## 5.` in order; in a repo with a build file, sections 1 to 4 hold text; each decision opens with its status line, `*<status> · YYYY-MM-DD*`, and none is marked superseded | R10, R35, R37 |
| If the repo has `openspec/`, it holds `config.yaml`, `specs/` and `changes/` | R42 |
| Each spec in `openspec/specs/` has a Purpose, and each of its scenarios a `- **Test:**` line naming files that exist, or `none` | R43 |
| Each scenario in `openspec/specs/` and in an open change has an ID label; in `openspec/specs/` no label is used twice and each is cited in the test files its `Test:` line names, and no file cites a label the specs do not have | R48 |
| No pinned template block from before 2026-11-24 is left in `md/` | R7 |
| No date or session id in `state.md` or `AGENTS.md`, except in a path or on a line marked `<!-- dated -->` | R20, R30, R32 |
| `md/docs/repo-template-sync.md` has a `synced:` commit | R31 |
| No change to `template/` or `README.md` here since that commit (skipped for repo-template itself) | R31 |
<!-- checks:end -->

### What it does not check

- R2: that `LOCAL.md` is git-ignored.
- R4: that `CLAUDE.md` adds nothing beyond the import.
- R20, R30, R32: what `state.md` and `AGENTS.md` say, beyond the dates and session ids the check finds.
- R19, R20, R30: the operator's matters, which are outside the repo: whether a step is on the matter it serves, whether work is written twice, and whether `/end` left the matter true. Nor whether a list of next steps is kept under a name other than the three the check looks for.
- R8: what an added folder's README says, and its row in `md/README.md`.
- R34, R41: that an analysis was written in the archive repo, and that the archive repo keeps the attribution.
- R40: links in files other than Markdown, and links into an archive repo that `AGENTS.md` (or, when it says so, a `LOCAL.md` on this machine) does not name.
- R10, R15 to R30, R36: the form of governing documents other than `ARCHITECTURE.md`, names, status lines, headers, open questions, what the handoff holds, what an issue says, threads, private names, which decisions belong in `ARCHITECTURE.md`, scheduled tasks, pushing.
- R37: whether `ARCHITECTURE.md`'s sections are short and true to the code.
- R33: which tool was chosen, and what was measured.
- R42: whether a repo without `openspec/` should have one, and OpenSpec's own form, which `openspec validate --all --strict` checks.
- R43 to R49: whether a document restates a spec, whether a named test or one that cites a label really checks its scenario, whether a label was given to another scenario, whether behavior changed without a change or left a spec untrue, what a step or an issue that carries out a change says, and where a change's decisions went.

## Layers

A client repo that keeps a DAG also follows [artifact-dag](https://github.com/markreveley/artifact-dag): its schema, its policy on claims, its tools and its `dag` skill. An *artifact*, a client repo that represents another repo in prose, figures, a command-line lab, a DAG and code anchors, is made from artifact-template, which builds on both. Nothing here says how a DAG or an artifact is kept; nothing there says how a client repo is laid out.
