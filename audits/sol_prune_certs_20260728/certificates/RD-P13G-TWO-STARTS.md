# PRUNE CERTIFICATE — RD-P13G-TWO-STARTS

Verdict: CERTIFIED

Category: INV

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `processKernel`, start construction and
`if(sts.size()!=2)return` at lines 57-58, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

`sts` contains every vertex with `in[i]==-1`; the exact predicate is
cardinality two. Both starts are retained in vertex-index order. There is no
chosen representative or tie.

## Full state and all downstream reads

Incoming state is the complete selected incidence list and complete
collision-free `out` and `in` arrays. Downstream reads both starts for
acyclic/spanning traversal, locates the required normalized start, and
derives the two path endpoints.

## Corrected-schema obligations

1. Initialization: all final incoming-link entries are scanned.
2. Expansion closure: every zero-indegree vertex is inserted in `sts`.
3. Prune preservation: an accepted two-path cover has exactly two
   zero-indegree path starts. The transition choice is complete at this site.
4. Acceptance: exactly the two retained starts are traversed and serialized.

## Composition

RD-P13E ensures `in` is a partial function and RD-P13F fixes `n-2` links.
This certificate is independent of the later acyclicity and spanning checks,
which are separately RD-P13H and RD-P13I.
