# PRUNE CERTIFICATE — RD-P04F-PATH-ACYCLIC

Verdict: CERTIFIED

Category: INV

Scope: packed l2 s1/s2 and s1/s2 twocolour path-cover catalogues

## Exact frozen sites

S1 function `k_path_covers`, nested `has_cycle`, lines 42-51, called in the
leaf predicate at line 56, in the three exact S1 sources listed by RD-P04.

S2 function `k_path_covers`, nested `cyc`, lines 42-51, called in the leaf
predicate at line 56, in archive member
`s2_j2_x0_complete_release/src/kernel_catalog_s2.py` and
`pro/theorems/s2_j2_x1_release/kernel_catalog_s2.py`.

## Exact predicate, order, and ties

The complete functional digraph is rejected exactly when traversal reaches a
vertex currently marked on the same traversal stack. Every vertex is used as
a traversal root if not previously finished. Root order affects no result;
there is no representative or tie.

## Full state and all downstream reads

Incoming state is the complete selected-edge list and complete `out` array
after the exact link-count leaf is reached. The local three-state traversal
array is temporary and complete. Downstream reads `out` again to build every
path from its start and to verify spanning coverage.

## Corrected-schema obligations

1. Initialization: every traversal state is zero at the complete-cover leaf.
2. Expansion closure: following the single outgoing pointer visits the full
   reachable chain from each unfinished vertex.
3. Prune preservation: a directed path cover is acyclic by definition. The
   transition choice is complete at this site, so a detected cycle cannot be
   removed by later acceptance processing.
4. Acceptance: only acyclic complete choices reach the start and spanning
   predicates.

## Composition

RD-P04D and RD-P04E establish exact link count and indegree before this leaf
test. RD-P04G and RD-P04H use the unchanged acyclic `out` array. Port
normalization occurs only after the cover passes.
