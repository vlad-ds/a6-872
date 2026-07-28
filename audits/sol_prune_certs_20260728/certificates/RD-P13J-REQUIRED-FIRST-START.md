# PRUNE CERTIFICATE — RD-P13J-REQUIRED-FIRST-START

Verdict: CERTIFIED

Category: O7

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `processKernel`, required-start selection and ordered endpoint
construction at lines 61-63, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

The cover passes iff one of its two starts is the exact edge index
`reqidx=idx[reqFlag]`. That start becomes `st1`; the other becomes `st2`.
Both cases are accepted and produce one ordered path pair. There is no score
or unresolved tie because the starts are distinct and `reqidx` identifies at
most one of them.

## Full state and all downstream reads

Incoming state is the complete spanning two-path cover, both exact starts,
the required selected-edge index, the complete `out` array, physical
generator IDs, and physical exit IDs. Downstream reads the first path's exit
and both endpoints of the second path, then relabels them from the fixed
first start in the search consumers.

## Corrected-schema obligations

1. Initialization: RD-P13A and RD-P13B ensure the normalized required
   incidence exists and is selected.
2. Expansion closure: every complete cover is tested, and either possible
   position of `reqidx` in the two-start list passes.
3. Prune preservation: under the full symbol action, any physical accepted
   ordered cover can relabel its chosen first start to `reqFlag`.
   Equivariance preserves both path endpoints and all later seam predicates.
4. Acceptance: consumers reconstruct all 720 first-start orientations from
   the normalized triple.

## Composition

This O7 slice is applied only after RD-P13G through RD-P13I have established
a complete two-path cover. RD-P13K then deduplicates and projects records
within the normalized interface. The independent equivariance receipt is the
external premise.
