# PRUNE CERTIFICATE — RD-P04H-PATH-SPANNING

Verdict: CERTIFIED

Category: INV

Scope: packed l2 s1/s2 and s1/s2 twocolour path-cover catalogues

## Exact frozen sites

S1 function `k_path_covers`, path traversal and final
`len(seen)==n` guard at lines 59-67, in the three exact S1 sources listed by
RD-P04.

S2 function `k_path_covers`, path traversal and final
`len(seen)==n` guard at lines 59-67, in archive member
`s2_j2_x0_complete_release/src/kernel_catalog_s2.py` and
`pro/theorems/s2_j2_x1_release/kernel_catalog_s2.py`.

## Exact predicate, order, and ties

Starting from every zero-indegree vertex, the code follows `out` to its end,
rejects any repeated vertex, and retains the cover only if the union of
visited vertices has cardinality `n`. Every passing cover is retained.
Traversal and start order affect only output order; there is no score or tie.

## Full state and all downstream reads

Incoming state is the complete selected incidence list, complete `out` and
`indeg` arrays, and the exact start list. The predicate retains every vertex
identity and each path's first and last selected incidence. Downstream reads
the physical generator at the first incidence, the physical exit at the
last, every selected pair for masks, and every path for ordering and
normalization.

## Corrected-schema obligations

1. Initialization: `seen` is empty and traversal begins from every exact
   start.
2. Expansion closure: the unique outgoing chain is followed to its terminal
   vertex for every start.
3. Prune preservation: an unvisited selected incidence is not represented by
   any emitted path and therefore cannot be an accepted spanning component
   cover; later normalization cannot add it.
4. Acceptance: only covers whose visited union is the complete selected set
   are serialized.

## Composition

This is the final structural path-cover predicate after RD-P04D through
RD-P04G. RD-P05 and RD-P14 may reorder or relabel the already complete path
tuple and retain exact masks; they do not alter spanning membership.
