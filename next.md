---
type: handoff
updated: 2026-11-30
---

# Next

> The ordered list of what's next, and nothing else. What is true now is in `state.md`. The first open step is mirrored in direction's `repo-manifest.md`: change this file with `/update-next`, or run it after a hand edit (R30).

1. **(agent)** Migrate every active client repo in direction's `repo-manifest.md` that has no sync record to the current rules: in each, run `/client-sync --migrate`, then `/update-next` (which merges old handoff files and moves State into `state.md`), then `/check-layout` until it passes. Skip the deprecated repos `_do`, `evals-cb`, `thread-archive` and `tuts`. agent-files, artifact-dag and stratta are done.
   - Old `next-agents.md` and `next-operator.md`: ableton-claude, agent-context-files-local, investigations, mark-reveley-site.
   - investigations also keeps its working material at the root, in `in-progress/<topic>/`: move it into the `md/` folders it belongs in (plans, docs), move its analyses to direction (R34), and repoint links. Its `posted/` and `templates/` are content, and stay.
   - State inside `next.md`: dotfiles, bookmarks, orchestrator, thread-based-dag, voice-agent-prototype.
   - `state.md` and `next.md` in place, no sync record: direction. Split its `agents.md` as R4 says, list its root data files as exceptions to R3 (R38), and rename `_cron/` to `_scheduled/` with every path that names it.
   - No handoff yet: artifact-todo, bias-buster, channels, eval-workshop, how-does-it-work, interpretability, manifold, manifold-mark, socrates.
2. **(agent, blocked on operator)** Fix item 2 of [md/issues/2026-11-30-rules-unclear-for-direction.md](md/issues/2026-11-30-rules-unclear-for-direction.md) once the operator rules on it: how far the check can find history in `AGENTS.md` beyond dates. Items 1, 3 and 4 are fixed.
3. **(agent)** Take up R35's `claims:` field in every synced client repo with decisions in `ARCHITECTURE.md` (agent-files, artifact-dag, stratta): `/client-sync` shows the change; give each decision's status line the claims in direction's `dag/` that record it, found by searching `dag/` for the decision's thread, or `claims: none`. Until then `/check-layout` reports each of their decisions.
