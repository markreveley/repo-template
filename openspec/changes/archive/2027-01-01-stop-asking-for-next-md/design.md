## Decisions

- **D1. A file that is left is one finding for the repo,** however many of the three names are there and whatever they hold. The finding is an instruction to move steps, which is one piece of work for a repo; a second finding for a date inside a file that is about to be deleted would send an agent to edit it.
- **D2. The finding says where the steps go, and names no tool.** A step goes onto the matter it serves or into an issue, and which of the two is a judgement about the operator's matters, which are outside the repo.
- **D3. The whole capability's spec is written now,** from the README's table of checks and the tests, as R47 asks of the first change to touch it. A scenario that no test checks says `none`; no test was added for a check this change leaves as it was.
- **D4. The README's table of checks stays.** It is the tool's own output (`--list-checks`), and a test keeps the two equal; the spec says what each check reports.
- **D5. `state.md` is still looked for in a `next.md`'s `## State` section,** when the repo has no `state.md`: a repo on the oldest layout then gets the finding for the file and the one that says where its State goes.

## Risks

- A list of next steps kept under any other name is not found. R30 rules it out; only a reader can tell.
- repo-template's own `next.md` is still at the root when this lands, so the check reports one finding here until its steps are moved. `tests/test_tools.py` expects exactly that finding while the file is there, and none once it is gone.
