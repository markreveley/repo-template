## Why

The operator's next steps have moved out of his repos: a step that one of his matters needs is a step on that matter, and work that serves no matter is an issue in `md/issues/` (R30). The check still asked every repo for a `next.md`, so a repo that had moved its steps failed, and the skills that fix findings would have written the file back.

## What Changes

- **BREAKING** The check no longer asks for `next.md` at the root (R1).
- A `next.md`, `next-agents.md` or `next-operator.md` that is still there is reported: one finding for the repo, which names the files and says where their steps go. The check reports nothing else about such a file. It no longer reads `next.md` for dates.
- `template/next.md` is gone, so `--init` starts a repo without one.
- The layout check gets its spec, which it did not have (R47).

## Capabilities

### New Capabilities

- `layout-check`: what `bin/check_layout.py` reports about a client repo, and how it is run.

### Modified Capabilities

None.

## Impact

`bin/check_layout.py`, `tests/test_tools.py`, the README (R1, R19, R20, R30, R32, R44, R45 and the check table) and `template/`. Every client repo that still has a `next.md` gets the one finding until its steps are moved.
