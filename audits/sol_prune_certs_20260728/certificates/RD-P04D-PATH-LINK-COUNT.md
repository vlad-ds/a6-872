# PRUNE CERTIFICATE — RD-P04D-PATH-LINK-COUNT

Verdict: CERTIFIED

Category: BND

Scope: packed l2 s1/s2 and s1/s2 twocolour path-cover catalogues

## Exact frozen sites

S1 function `k_path_covers`, lines 34-76, specifically `need=n-kpaths` at
line 41 and the partial-cardinality rejection at lines 52-56, in the three
exact `s1_family_search.py` sources listed by RD-P04.

S2 function `k_path_covers`, lines 36-76, specifically `need=n-kpaths` at
line 41 and the partial-cardinality rejection at lines 52-56, in archive
member `s2_j2_x0_complete_release/src/kernel_catalog_s2.py` and
`pro/theorems/s2_j2_x1_release/kernel_catalog_s2.py`.

## Exact predicate, order, and ties

At recursion depth `k`, a partial cover with `chosen>need` or
`chosen+(n-k)<need` is rejected. At the leaf, `chosen` must equal
`n-kpaths`. The optional outgoing edge for every source is explored in the
frozen source order. All exact-count choices pass; there is no score or tie.

## Full state and all downstream reads

Incoming state is
`(ordered selected edges, available transition targets per edge, recursion
position, chosen_link_count, required_path_count, partial_out,
partial_indegree)`. Downstream cycle, start, and spanning checks read the
complete `out` and `indegree` arrays and the unchanged selected-edge list.

## Corrected-schema obligations

1. Initialization: `chosen=0`, all outgoing entries are absent, and
   `need=n-kpaths` is exact.
2. Expansion closure: for each source the recursion explores no edge and
   every available target consistent with later independent predicates.
3. Prune preservation: a spanning cover of `n` vertices by exactly
   `kpaths` directed paths has exactly `n-kpaths` links. The lower and upper
   partial bounds are exact remaining-capacity bounds.
4. Acceptance: every leaf passed to later tests has the exact required link
   count.

## Composition

RD-P04C has fixed the vertex and available-transition sets. This count bound
runs before the leaf acyclicity/start/spanning predicates and does not choose
between equal-count covers. RD-P04E may reject target collisions during the
same recursion without invalidating the remaining-count bound.
