# PRUNE CERTIFICATE — RD-P07-SUPPORT-DISJOINTNESS

Verdict: CERTIFIED

Category: INV

Owners: all six Risk-D owner rows

## Exact frozen sites

Packed l2 s1:

- archive member
  `s1_j2_x0_complete_release_v2/compact_one_search.cpp`, functions `disj`,
  `uni`, and `solve1`, lines 4-5 and 32;
- archive member
  `s1_j2_x0_complete_release_v2/compact_two_all.cpp`, functions `disj`,
  `uni`, `solveHHKK`, `solveHKHK`, and `solveHKKH`, lines 4-5 and 30-59.

Packed l2 s2:

- archive member
  `s2_j2_x0_complete_release/src/compact_one_complete.cpp`, functions
  `disj`, `uni`, and `solve1`, lines 4-5 and 32;
- archive member
  `s2_j2_x0_complete_release/src/compact_two_complete.cpp`, functions
  `disj`, `uni`, `solveHHKK`, `solveHKHK`, and `solveHKKH`, lines 4-5 and
  35-61;
- archive member
  `s2_j2_x0_complete_release/src/beta1_same_search.cpp`, functions `disj`,
  `uni`, and `main`, lines 2 and 5.

Twocolour:

- `pro/theorems/s1_j2_two_colour_release/s1_j2_x1_one_colour.py`,
  functions `disj`, `rb2`, `ra2`, `rbetween2`, and `run`, lines 19-24,
  26-48, and 102-124;
- `pro/theorems/s1_j2_two_colour_release/s1_j2_x1_two_colour.py`,
  functions `disj`, `disjr`, `agg`, the four region-query functions, and
  `search_case`, lines 21-75 and 103-149;
- `pro/theorems/s2_j2_x1_release/s2_j2_port_search.cpp`, functions `disj`,
  `join`, the four region queries, `suffixQ`, and `searchCase`, lines 12,
  39-42, 51-71, and 75-84;
- `pro/theorems/s3_j2_x1_release/s3_j2_search_full.cpp`, functions `disj`,
  `uni`, the four queries, and `search_case`, lines 4-5, 24-40, and 74-113;
- `pro/theorems/s3_j2_x1_release/s3_j2_search_onehole.cpp`, functions
  `disj`, `uni`, the four queries, and `search_case`, lines 4-5, 24-40,
  and 86-89;
- `pro/theorems/s4_j2_maxsplit_release/s4_search_full.cpp`, functions
  `disj`, `uni`, the four queries, and `search_case`, lines 4-5, 24-40,
  and 74-113;
- `pro/theorems/s4_j2_maxsplit_release/s4_search_onehole.cpp`, functions
  `disj`, `uni`, the four queries, and `search_case`, lines 4-5, 24-40,
  and 86-89.

## Exact predicate, order, and ties

At every cited union the predicate is exactly
`class_intersection == 0` and `loop_intersection == 0`, over all two class
words and all three loop words. On pass, each word is bitwise ORed. The
tests occur before the union and before the carrier enters the next region.
Internal two-clean-record joins use the same predicate before aggregation.
All passing candidates are explored; there is no score, dominance relation,
extremal choice, or tie.

## Full incoming state and all downstream reads

The incoming state is
`(owner, case_id, region_index, ordered anomaly occurrences,
ordered chosen records, current external port, optional second kernel,
class_mask[2], loop_mask[3])`. Each candidate contributes ordered endpoints,
two class-mask words, and three loop-mask words. For full-boundary branches
the state also carries mandatory or forbidden boundary masks; these are
tested by the same five-word intersection.

Downstream reads the current exit to issue the next region query, every mask
word for later clean/anomaly/boundary intersections, and the complete union
for exact terminal completion. No selected support is subsequently removed.

## Corrected-schema obligations

1. Initialization: the accumulator is the exact first kernel mask, optionally
   unioned with the first exact region record only after the cited test.
2. Expansion closure: every outgoing record or oriented kernel is visited;
   each possible union is either emitted with the exact OR mask or rejected
   by the exact five-word intersection.
3. Prune preservation: rotation classes and loop vertices are unique global
   resources. Once an intersection is nonempty, later chronological
   extension cannot remove it, so every completion of that carrier violates
   the ownership invariant.
4. Acceptance: the terminal predicates consume only carriers produced by a
   sequence of pairwise-disjoint exact unions.

## Composition

RD-P06 fixes the seam and returns full support masks before this predicate.
RD-P08 returns the full vector and never projects the masks. RD-P10 removes
only exact duplicate five-mask suffixes after their endpoints are consumed.
RD-P11 and RD-P12 add mandatory-boundary conflicts after, and monotonically
on top of, the clean-support union. RD-P15 observes a witness only after the
last such union and terminal condition.
