# PRUNE CERTIFICATE — RD-P06-WEIGHT-EMPTY-REGION

Verdict: CERTIFIED

Category: INV / DIRECT

Owners: all six Risk-D owner rows

## Exact frozen sites

The packed l2 s1 archive member
`s1_j2_x0_complete_release_v2/compact_one_search.cpp` defines
`after`, `before`, and `between` at lines 22-24; member
`s1_j2_x0_complete_release_v2/compact_two_all.cpp` defines the same three
functions at lines 23-25. The packed l2 s2 archive members are
`s2_j2_x0_complete_release/src/compact_one_complete.cpp`, functions
`after`, `before`, and `between`, lines 22-24;
`s2_j2_x0_complete_release/src/compact_two_complete.cpp`, functions
`after`, `before`, and `between`, lines 27-29; and
`s2_j2_x0_complete_release/src/beta1_same_search.cpp`, function `orient`,
line 4.

The s1 twocolour release sites are
`pro/theorems/s1_j2_two_colour_release/s1_j2_x1_one_colour.py`,
functions `rb2`, `ra2`, `rbetween1`, `rbetween2`, and `regions_for`, lines
26-48 and 83-100; and
`pro/theorems/s1_j2_two_colour_release/s1_j2_x1_two_colour.py`,
functions `pre_records`, `post_records`, `between_records`,
`to_unknown_records`, and `region_defs`, lines 29-94.

The remaining exact sites are:

- `pro/theorems/s2_j2_x1_release/s2_j2_port_search.cpp`, functions
  `preQ`, `postQ`, `betQ`, and `unkQ`, lines 37-42;
- `pro/theorems/s3_j2_x1_release/s3_j2_search_full.cpp`, functions
  `query_pre`, `query_post`, `query_between`, and `query_unknown`, lines
  24-40;
- `pro/theorems/s3_j2_x1_release/s3_j2_search_onehole.cpp`, those four
  functions at lines 24-40;
- `pro/theorems/s4_j2_maxsplit_release/s4_search_full.cpp`, those four
  functions at lines 24-40; and
- `pro/theorems/s4_j2_maxsplit_release/s4_search_onehole.cpp`, those four
  functions at lines 24-40.

## Exact predicate, order, and ties

For a nonempty one-record region the kept predicate is exactly the recorded
left and right seam equalities. For a two-record region it additionally
requires the chronological internal seam to have weight 4. In the packed
engines, `after` and `before` enumerate the six exact weight-3
orientations and `between` additionally tests the opposite endpoint at
weight 3. In the positional s1-s4 engines, the region record carries
`wl`, `wr`, and `direct`, and the query tests literal equality with those
values.

For an empty interior region the sole record is the mask identity and is
kept iff the two adjacent anomaly ports have weight `direct`. An empty
exterior region is the identity unconditionally because it has only one
adjacent boundary and therefore no clean seam. All passing records are
retained. There is no score, extremal selection, iteration-order
representative, or tie rule.

## Full incoming state and all downstream reads

The incoming carrier is
`(owner, case_id, region_index, anomaly_pattern, occurrence_index,
category_ids, modes, wl, wr, direct, source_port, target_port,
ordered_candidate_records)`. Each candidate record contains its ordered
start and exit and the full 120-class and 144-loop support masks.

Downstream code reads the retained start or exit to form the next
chronological seam; it reads every support-mask word for disjointness and
union; and terminal code reads the accumulated masks for exact completion
or mandatory-boundary checks. No downstream read depends on rejected
construction history.

## Corrected-schema obligations

1. Initialization: every case supplies five ordered region descriptors, and
   each query is initialized with that exact descriptor and its adjacent
   physical port or ports.
2. Expansion closure: the cited functions iterate every record in each
   named category, both records in the only two-record order, every exact
   endpoint orientation, and every target port in an unknown-end query.
3. Prune preservation: seam weight is fixed once both adjacent endpoints
   are present. A failed equality cannot be repaired by appending later
   regions. The empty identity has exactly the support and endpoint
   behavior stated above.
4. Acceptance: every accepted carrier is a chronological concatenation of
   the exact region seams followed by the owner-specific terminal test.

## Composition

This predicate runs after the exact case and region descriptor is formed and
before RD-P07 support union. RD-P08 may substitute an equal full query
vector, but it does not alter the predicate or choose a member. RD-P15 can
stop only after all five region queries and the terminal owner predicate
have passed. The certificate is restricted to the cited six producers and
does not transfer to the separate frozen `(2,2)` column S3/S4 producers.
