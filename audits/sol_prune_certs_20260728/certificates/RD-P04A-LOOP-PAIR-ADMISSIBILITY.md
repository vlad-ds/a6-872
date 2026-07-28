# PRUNE CERTIFICATE — RD-P04A-LOOP-PAIR-ADMISSIBILITY

Verdict: CERTIFIED

Category: INV

Scope: S1-family two-loop catalogues used by packed l2 s1/s2 and s1
twocolour

## Exact frozen sites

Function `two_loop_kernels`, lines 110-124, in each exact source:

- archive member
  `s1_j2_x0_complete_release_v2/s1_family_search.py`;
- archive member
  `s2_j2_x0_complete_release/src/s1_family_search.py`;
- `pro/theorems/s1_j2_two_colour_release/s1_family_search.py`.

The files are hash-identical with SHA-256
`6a89e4878b84856c5d06b4f8e58805055cac088727120a255ab4b592acc773cd`.
The associated `three_chain_delta3_certificates.py` table construction at
lines 52-56 in each release asserts that the only pair strata are 0, 1, and
2.

## Exact predicate, order, and ties

At lines 112-114 the source iterates intersection strata
`tc.pairs_by_int` and rejects a loop pair iff its intersection count `r` is
not 1 or 2. Every pair in strata 1 and 2 is retained. Pair order is the
frozen table order and has no semantic effect. There is no score or tie.

## Full state and all downstream reads

Incoming state is `(first_loop, second_loop, intersection_count)` with the
complete five-class support of each loop. Downstream lines 115-123 form the
ten-incidence multiset, select the deficiency stratum, test its incidence
tree, enumerate path covers, and serialize ordered ports plus exact class and
loop masks. Every downstream field is determined by the two retained loop
IDs and later explicit choices.

## Corrected-schema obligations

1. Initialization: `pairs_by_int` partitions every unordered loop pair by
   its exact class-support intersection.
2. Expansion closure: both admitted strata are traversed and every pair in
   each is passed to the incidence-subset loop.
3. Prune preservation: the frozen table assertion proves there is no stratum
   above 2, so the predicate excludes exactly the intersection-zero pairs.
   Two loops in one connected component must share a selected class; a
   disjoint loop pair cannot become connected after the complete two-loop set
   is fixed.
4. Acceptance: every serialized two-loop S1 kernel came through one of the
   two admitted exact strata.

## Composition

This is the first S1 two-loop structural test. RD-P04B then selects the exact
incidence cardinality and RD-P04C tests the resulting tree. This certificate
does not transfer to the S2 metric general generator, whose connected
expansion is covered by RD-P16.
