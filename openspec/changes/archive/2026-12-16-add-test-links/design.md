## Context

R43 gives the link from a scenario to a file. OpenSpec has no link from a test back to a scenario. Its pull request [#1979](https://github.com/Fission-AI/OpenSpec/pull/1979) first proposed a comment holding the scenario's full name (`@spec capability > requirement > scenario`). In November it changed to ID labels in headings, because rewording a heading broke such links, and left the report on which IDs tests cite for later. It was open, and in no release, when read on 2026-12-16 at `a86b823`.

## Decisions

- **D1. Use that proposal's ID labels, not a form of our own (R33).** A label is in square brackets at the start of the heading, starts with a letter, contains a hyphen and ends in a number. If OpenSpec releases its own report, it can replace this script and the labels stay. Today's `openspec` reads a label as part of the name, so nothing breaks before then; a rename is matched by its label only once the proposal ships.
- **D2. Labels are opt-in per capability.** Requiring them would put a finding on every scenario a client repo already has. Within one spec it is all or none, so that a new scenario can't be left out unnoticed.
- **D3. The `Test:` line stays.** It is what says a scenario has no test (`none`), and it names the file to look in. The citation adds which test.
- **D4. A label is unique in the repo, not only in its capability.** A citation names no capability, so two scenarios with one label could not be told apart.
- **D5. A citation is checked only if its prefix is one the specs use.** `[UTF-8]` or `[x-1]` in code is then not mistaken for one. The cost: a citation with a mistyped prefix is not reported itself, but the scenario it meant is, as uncited.
- **D6. Markdown is not searched for citations.** Documents may name a label to talk about it.

## Risks

- A test can cite a scenario it does not really check. No script can tell; review does.
- The proposal may change again before it ships.
