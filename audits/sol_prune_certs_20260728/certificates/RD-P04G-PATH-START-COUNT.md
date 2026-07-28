# PRUNE CERTIFICATE — RD-P04G-PATH-START-COUNT

Verdict: CERTIFIED

Category: INV

Scope: packed l2 s1/s2 and s1/s2 twocolour path-cover catalogues

## Exact frozen sites

S1 function `k_path_covers`, start construction and rejection at lines
57-58, in the three exact S1 sources listed by RD-P04.

S2 function `k_path_covers`, start construction and rejection at lines
57-58, in archive member
`s2_j2_x0_complete_release/src/kernel_catalog_s2.py` and
`pro/theorems/s2_j2_x1_release/kernel_catalog_s2.py`.

## Exact predicate, order, and ties

`starts` contains exactly the vertex indices whose final indegree is zero.
The cover passes iff `len(starts)==kpaths`. All starts are retained in index
order for subsequent traversal. There is no selected start representative
and no tie.

## Full state and all downstream reads

Incoming state is the complete selected-edge list, final `out` array, final
`indeg` array, and requested `kpaths`. Downstream reads every start, follows
its full outgoing path, and serializes the physical start and terminal exit
of every path.

## Corrected-schema obligations

1. Initialization: starts are computed from every final indegree entry, with
   no omitted vertex.
2. Expansion closure: every zero-indegree vertex is included.
3. Prune preservation: an acyclic indegree-at-most-one digraph has one
   zero-indegree start per directed path, so a different count cannot
   represent the requested path-count stratum.
4. Acceptance: exactly `kpaths` path traversals are passed to the spanning
   and serialization stages.

## Composition

RD-P04E makes the indegree interpretation exact and RD-P04F excludes cycles.
RD-P04H next checks that the paths from all retained starts cover the full
selected incidence set. Path ordering and relabel normalization are later
RD-P05/RD-P14 operations.
