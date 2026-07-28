# PRUNE CERTIFICATE — RD-P13I-COVER-SPANNING

Verdict: CERTIFIED

Category: INV

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `processKernel`, complete-coverage predicate
`accumulate(vis.begin(),vis.end(),0)!=n` at line 60, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

After both acyclic start traversals, the cover passes iff the number of
visited vertices is exactly the complete selected-incidence count `n`.
Every passing cover is retained. There is no representative or tie.

## Full state and all downstream reads

Incoming state is the complete selected incidence list, exact visit vector,
complete `out` array, and both starts. Downstream reads the starts and
terminal vertices to derive ports and reads the selected incidences for the
normalized required edge. No missing vertex can be reconstructed later.

## Corrected-schema obligations

1. Initialization: `n` is the exact number of selected incidences and `vis`
   was formed by complete traversal from both starts.
2. Expansion closure: every reachable selected vertex is marked.
3. Prune preservation: a cover omitting a selected incidence is not a
   spanning component cover; later normalization or support projection
   cannot add it.
4. Acceptance: only a visit union equal to the complete selected set reaches
   port emission.

## Composition

RD-P13H has already guaranteed traversal without repetition. RD-P13J next
fixes which of the two complete paths is the normalized first path.
RD-P13K projects only after spanning is established.
