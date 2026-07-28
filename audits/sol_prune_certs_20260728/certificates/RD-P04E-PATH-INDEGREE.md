# PRUNE CERTIFICATE — RD-P04E-PATH-INDEGREE

Verdict: CERTIFIED

Category: INV

Scope: packed l2 s1/s2 and s1/s2 twocolour path-cover catalogues

## Exact frozen sites

S1 function `k_path_covers`, `indeg` initialization at line 41 and target
test/update at lines 71-73, in the three exact S1 sources listed by RD-P04.

S2 function `k_path_covers`, `indeg` initialization at line 41 and target
test/update at lines 71-73, in archive member
`s2_j2_x0_complete_release/src/kernel_catalog_s2.py` and
`pro/theorems/s2_j2_x1_release/kernel_catalog_s2.py`.

## Exact predicate, order, and ties

A candidate link `v -> t` is rejected exactly when `indeg[t]` is already
one. On recursion entry the bit is set; on backtrack it is restored to zero.
Every currently free target is explored. Target order changes only
enumeration order; no passing target dominates another and there is no tie.

## Full state and all downstream reads

Incoming state is the complete selected-edge list, available target lists,
partial `out` array, exact `indeg` array, recursion position, and chosen link
count. Downstream reads every `indeg` entry to identify starts and every
`out` entry for cycle and spanning traversal.

## Corrected-schema obligations

1. Initialization: every indegree is zero before any link is selected.
2. Expansion closure: each available transition is tried whenever its target
   indegree is zero, with exact restoration after the child returns.
3. Prune preservation: a union of vertex-disjoint directed paths has
   indegree at most one at every vertex. Adding later links cannot remove an
   existing second incoming link.
4. Acceptance: the start and spanning checks consume only partial choices
   maintained under this invariant.

## Composition

RD-P04D bounds link count independently. This invariant precedes RD-P04F
cycle rejection and RD-P04G start counting. No earlier normalization or
dedup has projected the selected transitions.
