# PRUNE CERTIFICATE — RD-P04C-CONNECTED-INCIDENCE-TREE

Verdict: CERTIFIED

Category: INV

Scope: packed l2 s1/s2 and s1/s2 twocolour kernel strata

## Exact frozen sites

The S1 predicate is function `is_tree`, lines 78-88, called from
`two_loop_kernels` at line 118, in:

- archive member
  `s1_j2_x0_complete_release_v2/s1_family_search.py`;
- archive member
  `s2_j2_x0_complete_release/src/s1_family_search.py`;
- `pro/theorems/s1_j2_two_colour_release/s1_family_search.py`.

The S2 metric wrapper invokes `enumerate_kernels` at
`kernel_catalog_s2.py` lines 92-100 in the exact archive and theorem files
named in RD-P04B. The general-generator connected-extension predicate is
certified at
`certificates/P3-L3-GENERATOR-CONNECTED-ATTACHMENT.md`, and its terminal
beta/connectedness conditions at
`certificates/P3-L3-GENERATOR-TERMINAL-CONSTRAINTS.md`.

## Exact predicate, order, and ties

`is_tree(E)` builds the complete bipartite incidence graph with nodes
`(0,class)` and `(1,loop)`, performs reachability from one node, and returns
true exactly when every node is reached and `|E|=|V|-1`. Every passing set is
retained. Start-node and adjacency iteration order do not affect the Boolean
predicate; there is no tie.

## Full state and all downstream reads

Incoming state is the full selected incidence set `E`, including both loop
IDs and every class ID. The predicate derives the complete node and adjacency
sets. Downstream reads all of `E` to derive every available transition,
endpoint, support mask, and path-cover vertex. No construction history is
discarded.

## Corrected-schema obligations

1. Initialization: every endpoint of every selected incidence is inserted in
   the exact bipartite graph.
2. Expansion closure: reachability traverses every adjacency from every
   reached node; S2 connected attachment enumerates every exact beta-zero
   extension under its linked certificate.
3. Prune preservation: a component kernel in this stratum must be a
   connected beta-zero incidence graph, which is precisely a tree. A
   disconnected or cyclic complete selected set cannot be repaired after
   selection is frozen.
4. Acceptance: path-cover enumeration receives only a complete connected
   beta-zero incidence set, and later serialization retains that exact set's
   masks.

## Composition

RD-P04B fixes the complete selected set before this test. RD-P04D through
RD-P04H choose transitions on that same vertex set and cannot alter
connectivity. General-generator state pruning is not duplicated here; it is
transferred through RD-P16.
