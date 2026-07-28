# PRUNE CERTIFICATE — P1-L2J1-FOURFULL-MODE

**Verdict:** CERTIFIED  
**Category:** INV  
**Owner/scope:** `cellclass:d4-l2j1-column`, clean chains adjacent to the
repeated component

`five_hole_j1_obstruction.py`, `endfull`/`mode_ok`, lines 105–118, rejects a
chain when an initial or terminal boundary marked by mode `i/t/b` contains at
least four consecutive zero-budget macros. Carrier is
`(ordered macro IDs,mode,initial/terminal full-run counts)`; downstream reads
the same physical endpoints, masks and boundary role. Initialization derives
mode from the exact layout position; expansion has the full chain; the
four-full wall forbids `>=4` in the marked direction, while unmarked `u`
survives; acceptance passes every shorter chain. The comparison is `>=4`, so
the forbidden equality is correctly rejected. The release's own bidirectional
720-state profile at lines 180–196 and the clean-room replay corroborate the
wall.
