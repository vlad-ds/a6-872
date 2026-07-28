# PRUNE CERTIFICATE — P1-L2J1-R1-CONSTRAINT-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owner/scope:** `cellclass:d4-l2j1-column`, dA=1 exact reconstruction

`r1_parallel.py`, `compact`, lines 24–29, and worker aggregation lines
31–89, substitute clean-chain histories by the exact tuple
`(U,LM,a2,n1,n2)`. `exact_d1_generic.py`, lines 16–24, performs the same
full-tuple dictionary dedup. Downstream exact reconstruction reads precisely
the clean class union, clean loop union, second boundary state, and the two
next clean starts; it reads no individual clean chain. Every raw carrier is
inserted, a removed tuple is exactly equal to a final-kept same-site tuple,
and equal tuples generate identical available loops, omitted incidences,
trees, path covers and terminal seams. Python set/dict hashing is only an
index; equality is full tuple equality.
