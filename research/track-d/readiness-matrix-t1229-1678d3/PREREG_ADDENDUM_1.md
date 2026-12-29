# PREREG addendum 1 (t1229-1678d3), 2026-12-29

Written after the PREREG seal and **before any script or output existed** (pre-collection). The only data seen after the seal: the `target_file`/`path`/`location` column values of L1, L2V, V1 and V2 (which files the items point at). No persistence, verdict-to-row or class computation had been done.

(An earlier sealing attempt of this addendum wrote an empty file because the shell here-document failed; that empty-file hash was overwritten by the seal below. Disclosed for completeness.)

A1. Items located in REG (`publication/2026-12/CLAIMS_REGISTER.md`: 15 L1 items, 41 L2V rows, V1 `C1N-04-CELL`) are persistence-checked in REG as in PREREG §5. A live REG item is attached to every matrix row that cites the register ID of the entry-table row containing its found line (the recorded line if not string-checkable). If that line is not an entry-table row, the item is attached to no row and is still listed in `blockers.csv` when it qualifies.

A2. One L1 item targets `sim/lab/d3_article/run_controls.py`. That file is added to the corpus and to the input hash list. The item is persistence-checked there and attached to no row (it is not manuscript text). It is listed in `blockers.csv` if it qualifies.

A3. V1 rows located at ART:71 with `(sentence n)` are line-located at ART line 71 and are NOT-STRING-CHECKABLE (PREREG §4).

No rubric, precedence, control or row rule is changed.
