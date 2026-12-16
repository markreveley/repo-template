# Architecture

**What this file is for.** How the thing is built: the parts, what flows
between them, where the boundaries are, and the decisions that shaped it
with their reasons. A reader who is about to change how the parts fit reads
this first. It describes what is built; where it describes a target instead,
the status line says so and names what gates the build.

**Changed by:** a design decision.

**Required:** in a repo that builds code, with sections 1 to 4 written
(repo-template R37). Keep them short and link to the repo's longer
documents for detail, so the two do not drift apart.

**Belongs here:** the parts and their responsibilities; the data and
control flow between them; the interfaces at the boundaries; the invariants
the design keeps; each decision about how the work is built, with the
alternatives considered and why they lost, including the method, the
toolchain and the libraries it depends on; the milestones, if the
architecture is being built in stages.

**Does not:** what the software does (`openspec/specs/`, linked from here;
repo-template R43), how to use the thing (`../docs/`), the file formats
(`SCHEMA.md`), the rules of conduct (`POLICY.md`), the order of work
(`../plans/`).

**Form.**

```
# <name>: architecture

> Status: <draft vN | built> · YYYY-MM-DD · <describes what is built | the target, gated by ...>

## 1. Thesis
<one paragraph: what the thing is, in a sentence a reader can test the rest against>

## 2. Parts
## 3. Flow
## 4. Boundaries and invariants
## 5. Decisions
### D1. <decision>
*<proposed | accepted | built> · YYYY-MM-DD*

<the choice, the alternatives, why>
```

Sections and decisions are numbered so other documents cite them
(`ARCHITECTURE §4`, `ARCHITECTURE D3`).

- A plan's decision moves here under the next number as soon as the
  operator accepts it, built or not, and the plan links to it. So does a
  decision in an OpenSpec change that binds later work (repo-template R46).
- The line under a decision's heading gives its status and the date of
  that status, and changes when the status does (repo-template R35).
- The analysis and thread a decision came from, and the ratified statements
  that record it, are in the archive repo, which lists them against the decision and
  links to it here; nothing here links to them (repo-template R40, R41).
  The ratified statements hold the operator's words; the decision here
  summarises them.
- Only decisions in force are here. One that no longer holds is deleted,
  and one that holds in part is cut to that part; the decision that takes
  its place does not name it. git has the old text (repo-template R35).
- A deleted number is never used again: a new decision takes the number
  after the highest ever used.
