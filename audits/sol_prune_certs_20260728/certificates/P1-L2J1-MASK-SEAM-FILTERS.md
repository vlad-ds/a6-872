# PRUNE CERTIFICATE — P1-L2J1-MASK-SEAM-FILTERS

**Verdict:** CERTIFIED  
**Category:** INV/DIRECT  
**Owner/scope:** `cellclass:d4-l2j1-column`, direct full and clean joins
outside stopped `s1_full_hash`

Sources include `full_branch_early.py` lines 12–74,
`full_branch_parallel.py` lines 14–52, and `s1_full_parallel.py` lines 14–52.
Every query fixes the exact W3/W4 predecessor/successor seam; candidates are
then rejected on class-mask or loop-mask intersection with the repeated
component or already chosen clean chains. Carrier is
`(location,layout,repeated ports/class mask/loop mask,ordered chosen clean
records,current masks,next boundary ports)`. Downstream reads only those exact
ports and masks. Query tables enumerate every exact-weight seam; class and
loop supports are monotone, and any collision violates simple-cover
disjointness; every collision-free candidate continues. No exact-complement
equality is used here. This certificate explicitly excludes
`s1_full_hash.py`, whose default-domain site is FAILED.
