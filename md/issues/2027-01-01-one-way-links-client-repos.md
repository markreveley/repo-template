# Finish the client repos step of the one-way-links plan

> Status: open · waits on an agent

Three of the four steps of the [one-way-links plan](../plans/2026-12-01-one-way-links/one-way-links.md) are done. The client repos step is open: the two client repos the plan names still link into their archive repo, against R40. One of them was checked on 2027-01-01 and had such links in 32 lines of its Markdown files.

Take the links out of both, naming the analysis or thread in words where the text needs it, then set the plan done.

Done when `bin/check_layout.py` reports no R40 finding in either repo, with its archive repo named so that the check can read it (R39), and the plan's status line says done.
