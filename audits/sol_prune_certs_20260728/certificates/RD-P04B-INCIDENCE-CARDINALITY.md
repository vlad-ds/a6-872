# PRUNE CERTIFICATE — RD-P04B-INCIDENCE-CARDINALITY

Verdict: CERTIFIED

Category: BND / INV

Scope: packed l2 s1/s2 and s1/s2 twocolour kernel strata

## Exact frozen sites

The S1 sites are functions `singleton_kernels`, lines 99-108, and
`two_loop_kernels`, lines 110-124, in:

- archive member
  `s1_j2_x0_complete_release_v2/s1_family_search.py`;
- archive member
  `s2_j2_x0_complete_release/src/s1_family_search.py`;
- `pro/theorems/s1_j2_two_colour_release/s1_family_search.py`.

The S2 wrapper sites are function `catalogue`, lines 92-101, in archive
member `s2_j2_x0_complete_release/src/kernel_catalog_s2.py` and
`pro/theorems/s2_j2_x1_release/kernel_catalog_s2.py`. They pass exact
`target_loops`, `target_beta=0`, and `target_delta=delta` to the
general generator. Its literal subset predicate is separately certified at
`certificates/P3-L3-GENERATOR-SUBSET-DEFICIENCY.md`.

## Exact predicate, order, and ties

The S1 singleton loop enumerates every combination of size `5-d`; the
two-loop loop enumerates every combination of size `10-d`. The S2 wrapper
keeps only records emitted for the exact requested `delta`. No best subset or
representative is selected. Combination order is irrelevant and all passing
subsets are retained.

## Full state and all downstream reads

Incoming state is
`(loop_ids, complete incidence list, requested loop_count, requested delta,
requested path_count)`. The selected subset `E` is retained in full.
Downstream reads every `(class,loop)` pair to test connectivity, derive
physical transitions and endpoints, form exact class/loop masks, and build a
spanning path cover.

## Corrected-schema obligations

1. Initialization: the complete five-incidence list of each selected loop is
   formed before selection.
2. Expansion closure: `combinations` enumerates every subset of the exact
   required size; the S2 generator expands every state under its linked
   subset certificate.
3. Prune preservation: deficiency is exactly the number of omitted
   incidences, so a subset of any other cardinality belongs to a different
   frozen file stratum and cannot complete the requested carrier.
4. Acceptance: emitted records retain exact masks derived from `E` and are
   written only to the matching `(loop_count,path_count,delta)` catalogue.

## Composition

RD-P04A has already restricted only the S1 two-loop pair domain. RD-P04C
tests connectivity after the complete exact-size subset exists. RD-P04D
through RD-P04H operate on that unchanged selected set. RD-P05 and RD-P14
normalize only after all path-cover predicates pass.
