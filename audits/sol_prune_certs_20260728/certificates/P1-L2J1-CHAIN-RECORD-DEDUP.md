# PRUNE CERTIFICATE — P1-L2J1-CHAIN-RECORD-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB/O7  
**Owner/scope:** `cellclass:d4-l2j1-column`, transformed clean catalogues

`five_hole_j1_obstruction.py`, lines 120–164. Every template is transported
by all 720 symbol relabelings. `all_records` deduplicates on the complete
transformed ordered macro-index tuple `tc`; the final-kept first row is then
converted to `(chain,start,exit,class union,loop set)`. Full incoming carrier
is `(spec,mode,template index,relabel action,tc)`; downstream reads only the
derived record fields, all functions of `tc`. Initialization tries every
template/action; relabel is a bijection preserving weights and incidences;
same `tc` gives identical downstream language; every distinct `tc` is kept.
This is exact tuple equality, and O7 applies only to the all-720 relabel
transport, not to a hash or unproved first-row quotient.
