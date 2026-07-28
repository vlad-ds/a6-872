# PRUNE CERTIFICATE — P1-L2J1-BETA1-UNICYCLE

**Verdict:** CERTIFIED  
**Category:** INV/SUB/DIRECT/O7  
**Owner/scope:** `cellclass:d4-l2j1-column`, s=2 beta-one local branch

`beta1_s2_search.py`, lines 12–61, visits every unordered pair of 144 loops,
retains exactly two shared classes, forms all ten incidences, and enumerates
every one-path trail through the shared complete proper/improper component
adjacency supplied by `component_data`. It normalizes each physical start to
`123456`, transports the exit and full masks, and exact-set deduplicates.
Carrier is `(loop pair,full incidence E,ordered trail,start,exit,class/loop
masks,relabel action)`. Downstream clean-triple search reads the normalized
exit and both masks. Every connected full beta-one two-loop component has
exactly two shared classes; every trail start and successor is tried; exact
tuple duplicates have equal language; symbol relabel preserves acceptance.
The clean-room replay finds zero local one-path records, so later outer filters
are vacuous.
