# PRUNE CERTIFICATE — RD-P13H-COVER-ACYCLIC

Verdict: CERTIFIED

Category: INV

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `processKernel`, two-start traversal and repeated-vertex rejection
at line 59, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

Starting at each of the two exact starts, the code follows the complete
`out` function and rejects immediately if it reaches any already visited
vertex. Both starts are tried. Start order affects only which traversal
detects a violation; there is no score or tie.

## Full state and all downstream reads

Incoming state is the complete selected incidence list, complete `out`
array, and exact two-start list. The local visit vector records every
traversed vertex. Downstream reads that same vector for the separate spanning
predicate and reads `out` to find both terminal endpoints.

## Corrected-schema obligations

1. Initialization: the visit vector is zero for all selected vertices.
2. Expansion closure: traversal follows every outgoing link reachable from
   each exact start.
3. Prune preservation: a directed path cover cannot repeat a vertex or
   contain a directed cycle. The complete link choice cannot be repaired by
   later processing.
4. Acceptance: only nonrepeating traversals reach spanning and port
   serialization.

## Composition

RD-P13G supplies exactly two starts. RD-P13I separately tests whether their
acyclic traversals cover every selected vertex. Required-start normalization
and projection occur later.
