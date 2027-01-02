# Whether a link pins a commit, as a rule for every client repo

> Status: open · waits on the operator

The convention today, written nowhere:

- Pin a link to a commit (`…/blob/<commit>/<path>?plain=1#L<n>`) when the text around it describes or quotes what is there, as audits, reviews, issues, analyses and attribution entries do. A pinned link shows what the writer saw, and later changes do not reach it.
- Link the current file when the text only says where something lives, as READMEs and plans do.

The operator agrees with the convention as stated. What is left to decide is where it is written:

- as a rule in the README with a check, reaching every client repo through `/client-sync`; or
- nowhere, until it can be ratified as a statement in socrates' record (socrates' plan `ratified-in-threads`).

Done when you have said which; if it is a rule, when the README has it and the check covers it.
