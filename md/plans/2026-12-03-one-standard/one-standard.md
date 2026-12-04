# One standard: the gaps left in the layout

> Status: proposed · 2026-12-03

The aim is one layout every repo follows, so that where any file goes is never in question. An audit and best-practice review of repo-template, read at commit `0232674` and kept as an analysis in the archive repo, found contradictions, gaps and awkward mechanisms. Rechecked against `b750b08`, about half of it has since been done: the `template/` folder, one `next.md` beside `state.md`, optional governing documents, the sync record in place of pinned text, the Python tools, a short `AGENTS.md`, no `analysis/` folder, and the handoff form in `template/`. This plan holds only what is still open.

The analysis also mapped two voice-agent prototypes against the template. Their layouts are not this plan's business; the conventions they proved in use are, and appear below as D5, D7 and D9.

## Small fixes

These need no ruling: each is a place where repo-template disagrees with itself or says something untrue.

- **S1.** `template/AGENTS.md`, "Read first" item 3, names four governing documents and leaves out `DOCTRINE.md`. Add it: read before arguing for or against a rule.
- **S2.** The README's layout lists `LICENSE` as `MIT`, but R1 does not require it and R2 says it "may" sit at the root. An MIT licence in a private repo grants nothing anyone uses. Say that a public repo carries an MIT `LICENSE` and a private repo may leave it out.
- **S3.** `template/md/tested/README.md` says a report "is opened by the tool that starts the run". repo-template ships no such tool. Say it is opened when the run starts, by hand or by the repo's own tool.
- **S4.** `template/.gitignore` lacks `.env*` and `.DS_Store`. Add them.

## Decisions

All proposed except D6, dropped. Each has the recommendation first.

- **D1. Homes for agent tooling.** Allow `.claude/` (settings, and repo-local skills as `.claude/skills/<name>/SKILL.md`, where Claude Code loads project skills in the cross-tool Agent Skills format) and `.github/` (CI, issue and PR templates, `CONTRIBUTING.md`, `SECURITY.md`, which GitHub reads there before the root). A repo whose product is skills for other repos keeps them in a root `skills/` and says so in its README's table. Today no rule names any of these, and R3 bans `CONTRIBUTING.md` and `SECURITY.md` at the root without saying where they go.
- **D2. A fixed home for defined terms.** Add `GLOSSARY.md` as a sixth optional governing document (R10, R11): each term defined once, with the words not to use and the term that replaces each. R8 mentions a `glossary/` folder in use elsewhere, but there is no default, so each repo invents one. The alternative is a seventh default folder, `md/glossary/`.
- **D3. No superseded copies, and a place for scratch.** No tracked file is an old copy of another (`z old plan.md`, `plan-v1.md`): git keeps history. Working files go in a git-ignored `.scratch/`, added to `template/.gitignore`.
- **D4. Files a document uses sit beside it.** An image, diagram, PDF or data file that a document in `md/` uses sits beside it, and the document becomes a folder, `<topic>/<topic>.md`, as `template/md/docs/README.md` already allows for a topic that needs several files. Today only a plan's folder says this.
- **D5. Rule IDs carry their category.** `POLICY.md` and `DOCTRINE.md` number rules as `<category>-NN` (`vc-04`, `name-01`), one section per category, never reused; a rule names the doctrine it serves (`(serves doc-03)`), or says it has none yet. Both prototypes moved to this independently: an ID says where the rule lives, survives reordering and is easy to say aloud. It also retires the unexplained `T1` in `template/md/governance/DOCTRINE.md`. Repos with `P`-numbered rules keep them; the form applies to new documents unless the operator wants a migration.
- **D6. A decision keeps its number when it moves.** *Dropped by the operator, 2026-12-04: a moved decision takes the file's next number, and under the [decisions-in-the-record plan](../2026-12-04-decisions-in-the-record/decisions-in-the-record.md) there may be no numbers at all (its D3).* R27 moves an accepted plan decision into `ARCHITECTURE.md` under that file's next number, so `<plan-slug> D2` becomes `ARCHITECTURE D7` and citations of the old number break. Recommend: a plan that proposes a decision about how the repo is built numbers it with `ARCHITECTURE.md`'s next free number from the start, so R27 moves it without renumbering. The alternative, a `decisions/` folder with one file per decision (MADR), adds a folder and still needs R36's single home.
- **D7. Test reports have short, speakable IDs.** `tested/` names become `tNN-YYYY-MM-DD-<kind>.md`. `t09` can be cited from a findings document and said aloud by voice; `2026-11-10-1430-install` can be neither. R15 still holds: the date is in the name.
- **D8. `docs/` and lowercase names, together or not at all.** `md/` becomes `docs/`, `md/docs/` becomes `docs/guides/`, and every name is lowercase except those a tool looks for (`README.md`, `AGENTS.md`, `CLAUDE.md`, `LICENSE`, `CHANGELOG.md`, `SKILL.md`). Tools expect `docs/` (GitHub reads community files from it; MADR defaults to it), `md/docs/` nests one "docs" inside another, and text to speech spells capitalised names letter by letter. The cost is a migration in every client repo through `/client-sync --migrate`, with links repointed. Recommend doing both or neither; this is the most disruptive item here and the least urgent.
- **D9. Notes on outside tools have a home.** What an agent learns by use about a connected tool or service (a call's quirks, its limits) goes in `md/docs/tools/<tool>.md`, checked before the tool is used and added to after. One prototype kept such notes and relied on them.
- **D10. A Google Drive copy mirrors the repo.** A repo with a Drive working copy keeps the same paths in both, holds text as Google Docs there, and keeps a spreadsheet in the repo as one CSV per tab. Nothing lives only in Drive. Both prototypes depended on this; it belongs in the layout rather than in each repo.

Each accepted decision about how repo-template is built moves to [`ARCHITECTURE.md`](../../governance/ARCHITECTURE.md) (R27); each that changes what a client repo holds becomes a rule in the README.

## Dropped from the analysis

- `.layoutignore`: not needed. The rules govern `md/` and name the root's documents; Markdown content folders elsewhere at the root are already allowed as content.
- Folding `audits/` and `issues/` into fewer folders: with `analysis/` gone, three dated folders remain, and their lines are clear enough.
- Copier for template sync: `bin/client_sync.py` and R31 now do the job with one record file.

## Steps

1. **(agent)** Make S1 to S4 in `template/` and the README, run the tests and `bin/check_layout.py`, and push.
2. **(operator)** Rule on D1 to D10: accept, change or drop each.
3. **(agent)** Write the accepted decisions: rules in the README, the forms in `template/`, checks in `bin/check_layout.py` with the README's table and the tests, and the decisions about repo-template itself in `ARCHITECTURE.md`. Add the plan's entry to the archive repo's attribution list (R41).
4. **(agent)** Take the changes up in each client repo with `/client-sync`; D8, if accepted, with `--migrate`.

## Waits on

The operator's rulings (step 2). Step 1 does not wait.
