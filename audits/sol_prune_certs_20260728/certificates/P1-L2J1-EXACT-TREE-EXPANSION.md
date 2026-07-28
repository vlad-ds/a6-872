# PRUNE CERTIFICATE — P1-L2J1-EXACT-TREE-EXPANSION

**Verdict:** CERTIFIED  
**Category:** INV/BND/DIRECT  
**Owner/scope:** `cellclass:d4-l2j1-column`, dA=1 exact one-hole tree

`exact_d1_generic.py`, lines 25–58 (equivalently
`exact_constraints.py` lines 13–46), forms every clean-disjoint full loop,
tries every deficient loop and omitted incidence, rejects support collision
or omission of a mandatory boundary incidence, then grows levels by every
unused full loop intersecting the current class union in exactly one class.
It emits only states containing both mandatory boundary loops, asserts the
incidence-tree edge identity, enumerates all two-path covers, requires starts
at the two physical boundary states, and checks both final W3 seams.

Full carrier is
`(U,cleanL,a2,n1,n2,D,om,loop mask,class mask,exact selected incidence E,
two ordered path records)`. Every field used downstream is retained.
Connected incidence-tree expansion has a leaf ordering in which each added
loop intersects the previous tree once, so every legal tree is reached;
collisions and wrong omitted mandatory incidences cannot be repaired;
`maxL` is the proved branch loop cap and equality is visited. Acceptance is
the exact two-path/seam predicate.
