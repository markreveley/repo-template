# md/

The repo's documents about itself and its work. The six folders below
exist in every repo, each with its README, whether or not anything is in it
yet (repo-template README, R5 and R6).

| folder | holds | file name |
|---|---|---|
| [`governance/`](governance/README.md) | the documents that govern the repo | the five fixed names |
| [`docs/`](docs/README.md) | how to use and work on what the repo holds | `<topic>.md` |
| [`plans/`](plans/README.md) | what will be done, in order, and what it waits on | `YYYY-MM-DD-<slug>/<slug>.md` |
| [`issues/`](issues/README.md) | dated findings against something, and work to be done that serves no matter | `YYYY-MM-DD-<slug>.md` |
| [`audits/`](audits/README.md) | a dated reading of the repo against what it claims to be | `YYYY-MM-DD-<slug>.md` |
| [`tested/`](tested/README.md) | one report per run of something only a run can check | `YYYY-MM-DD-HHMM-<kind>.md` |

These files in repo-template's `template/md/` say what belongs in each
folder and what does not. In a repo, each folder's README says what is in it
there and links to the matching file here (R7). The repo's analyses
are listed under the repo in its archive repo, with the plans and decisions
here that rest on them (R34, R41). Nothing here links into the archive repo
(R40). A repo may add a folder
(`glossary/` exists elsewhere) if it gives it a README that says what belongs
there and how files are named, and a row in its `md/README.md` table (R8).

Where a document goes when it could go in two places:

- It says what the software does, or plans a change to how it behaves: not
  here. It is a spec or a change in `openspec/` (repo-template R42).
- It says what to do next: a plan, when it lays out a body of work with its
  steps and decisions; an issue, when it is one piece of work, or one question
  with the work that waits on it, that no matter of the operator's needs yet
  (repo-template R30). It says what was found (a comparison, a
  reading of a source, the result of an experiment, a research report): an
  analysis, which is not kept in the repo. It is written in the archive repo,
  which records the plan that rests on it (repo-template R34, R41). A document
  that does both is an analysis in the archive repo whose recommendations
  become a plan's steps here; the archive repo links the two, and the plan
  names the analysis at most in words (R40).
- It records a problem in something: an issue. Something was learned from
  fixing it: `docs/`.
- It is a rule, a format, a method, a design or a principle that the repo
  lives by: governance. One that applies to one piece of the repo only:
  `docs/`.
- An open question that work waits on is the operator's step on the matter,
  or the issue that holds the work; any other goes in the plan it is about
  (repo-template R19).
