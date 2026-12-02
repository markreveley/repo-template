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

**Does not:** how to use the thing (`../docs/`), the file formats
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
*<proposed | accepted | built | superseded by Dn> · YYYY-MM-DD · analysis: <link or none> · thread: <link or none> · claims: <links or none>*

<the choice, the alternatives, why>
```

Sections and decisions are numbered so other documents cite them
(`ARCHITECTURE §4`, `ARCHITECTURE D3`).

- A plan's decision moves here under the next number as soon as the
  operator accepts it, built or not, and the plan links to it.
- The line under a decision's heading gives its status, the date of that
  status, the analysis and thread it came from, and the claims that record
  it, all in the archive repo. The claims hold the operator's words; the
  decision here is the index to them and summarises them. The line changes when the
  status does, or when a claim is added.
- A decision that no longer holds is marked `superseded by Dn` and kept,
  so a number is never reused. Read in order, the decisions are a dated
  record of how the design was settled.
