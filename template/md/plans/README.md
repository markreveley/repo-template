# plans/

What will be done, in what order, and what it waits on. A plan is the
bridge from an analysis's recommendations to the steps on a matter and the
issues that carry it out (repo-template R30).

**Belongs here:** a plan of work with its steps in order, the decisions it
rests on, and the questions it waits on; the reference material a plan
needs beside it.

**Does not:** a change to how the software behaves (a change in
`openspec/changes/`, repo-template R44), findings (those are the analysis behind the plan, in the
archive repo, which links the plan to it; repo-template R34, R41), a link
into the archive repo (R40), finished
work (delete the steps; git history holds them), the current next step
(that is a step on a matter, or an issue, which links back to the plan it
comes from).

**Names:** `YYYY-MM-DD-<slug>/<slug>.md`, the date being the day the plan
was written. The folder holds anything the plan carries with it.

**Form:** the first line after the title is a status line, updated when the
plan changes:

```
> Status: proposed · YYYY-MM-DD
```

Status words: `proposed`, `accepted`, `in progress`, `done`, `dropped`.
Decisions are numbered (`D1`) so steps and other documents cite them;
outside the plan, cite them with its slug (`<plan-slug> D1`). A decision
moves to `governance/ARCHITECTURE.md` under its next number as soon as the
operator accepts it, and the plan links to it. A
question in a plan becomes the operator's step on the matter, or an issue that
waits on him, when the work that waits on it comes up (repo-template R19).
