# issues/

Two kinds of document. A dated finding against something: a bug, a place
where a document disagrees with the code, a review's defects, a security
advisory draft. And work to be done that serves none of the operator's
matters: it waits here, and becomes steps when a matter needs it
(repo-template R30). An issue file is the full record; a tracker entry
(GitHub Issues) is the pointer to it, and the file says which tracker entry
it was filed as.

**Belongs here:** for a finding, where it was seen (path and line at a named
commit), what was expected, the evidence, and what was done or proposed. For
work to be done, what has to be decided or done, in words that need no other
file, and what done means.

An issue is a piece of work, not a step. A question for the operator and the
work that waits on his answer are one issue. So are steps that only make
sense in order: they stay a numbered list inside it.

**Does not:** a step that one of the operator's matters cannot be finished
without (it is a step on the matter, and is written there only), the fix's
design (a plan), a change to how the software behaves (a change in
`openspec/changes/`, which the issue names in one line; repo-template R45),
what was learned in general (`docs/`), a finding about an outside project
that is not reported anywhere (file it or drop it), a link into the archive
repo (repo-template R40).

**Names:** `YYYY-MM-DD-<slug>.md`. Where several findings share a subject
and a date, one file per subject with a numbered list, and a README in this
folder indexing them with their tracker links.

**Form:** the first line after the title is a status line, which says who
the issue waits on:

```
> Status: open · waits on the operator
```

or `waits on an agent`. When it is done, or no longer holds, the line becomes
`> Status: closed`, with what was done in a line under it, and the file
stays: a list of the repo's open issues leaves it out. An issue without a
status line is read as open.

A finding then opens with a table: what was checked, at which commit, when
it was rechecked, where it was reported. Then the items, each with its
location, expected, observed, and status.
