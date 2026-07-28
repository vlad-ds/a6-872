# PRUNE CERTIFICATE — RD-P08-QUERY-CACHE

Verdict: CERTIFIED

Category: SUB

Owners: all six Risk-D owner rows

## Exact frozen sites and exact keys

Packed l2 s1 archive:

- member `s1_j2_x0_complete_release_v2/compact_one_search.cpp`, `Key1`,
  `Key2`, `CA`, `CB`, `CC`, `after`, `before`, and `between`, lines 20-24;
- member `s1_j2_x0_complete_release_v2/compact_two_all.cpp`, `Key1`,
  `Key2`, `CA`, `CB`, `CC`, `after`, `before`, and `between`, lines 21-25.

Packed l2 s2 archive:

- member `s2_j2_x0_complete_release/src/compact_one_complete.cpp`, `Key1`,
  `Key2`, `CA`, `CB`, `CC`, `after`, `before`, and `between`, lines 20-24;
- member `s2_j2_x0_complete_release/src/compact_two_complete.cpp`, `Key1`,
  `Key2`, `CA`, `CB`, `CC`, `after`, `before`, and `between`, lines 25-29;
- member `s2_j2_x0_complete_release/src/beta1_same_search.cpp`, object
  `cache` at line 2 and function `orient` at line 4.

The packed `Key1` is exactly `(cat, endpoint)` and `Key2` is exactly
`(cat, source, target)`. `CA`, `CB`, and `CC` are separate namespaces. The
beta-one key is exactly `(cid + 1, typ, a, b)` packed at line 4, with `typ`
distinguishing before, between, and after.

S1 twocolour:

- `pro/theorems/s1_j2_two_colour_release/s1_j2_x1_one_colour.py`,
  `rb2`, `ra2`, `rbetween1`, `rbetween2`, and `specs_for_mode`, lines 26-48
  and 57-59; each `lru_cache` key is the complete Python argument tuple;
- `pro/theorems/s1_j2_two_colour_release/s1_j2_x1_two_colour.py`, `tker`,
  `pre_records`, `post_records`, `between_records`, and
  `to_unknown_records`, lines 19-20 and 29-75; each key is the complete
  argument tuple, including ordered `specs`, ordered `modes`, and every
  external endpoint or weight.

S2 twocolour:

- `pro/theorems/s2_j2_x1_release/s2_j2_port_search.cpp`, cache objects and
  functions `preQ`, `postQ`, `betQ`, and `unkQ`, lines 37-42. Their keys are
  respectively `(rid,target)`, `(rid,source)`, `(rid,source,target)`, and
  `(rid,source)`, with separate maps for the equal-shaped keys.
- The same file, `Csuf` and `suffixQ`, lines 50-71. The exact key is
  `(dk,gid,ks,ph2s,ph2e)`. For pattern 0 the projected H2 ports are zero
  because lines 57-59 do not read them; patterns 1 and 2 retain both H2
  ports. `useFullReq` is fixed for the process invocation and the suffix
  cache is cleared between batch subjobs at lines 89-98.

S3 and S4 twocolour:

- `pro/theorems/s3_j2_x1_release/s3_j2_search_full.cpp`, `Key4`, `cacheRec`,
  `cacheUnk`, and four query functions, lines 19-40;
- `pro/theorems/s3_j2_x1_release/s3_j2_search_onehole.cpp`, those objects
  and functions at lines 19-40;
- `pro/theorems/s4_j2_maxsplit_release/s4_search_full.cpp`, those objects
  and functions at lines 19-40;
- `pro/theorems/s4_j2_maxsplit_release/s4_search_onehole.cpp`, those objects
  and functions at lines 19-40.

Their exact key is `(case_index, region_index, a, b, query_type)`;
`query_type` is 0 for pre, 1 for post, 2 for between, and 3 for unknown.

## Predicate, order, and ties

The replacement predicate is literal key equality under the declared C++
equality operator or Python tuple equality. A miss computes and stores the
entire vector. A hit returns that entire final-kept vector. No Boolean,
minimum, maximum, first member, score, or tie representative is cached.
Hash values only select buckets; equality resolves collisions.

## Full incoming state and all downstream reads

The logical incoming query state is
`(owner, immutable_catalogue_identity, case_or_geometry_id, region_id,
query_type, ordered_category_ids, ordered_modes, left_weight, right_weight,
direct_weight, source, target, anomaly_deficiency, kernel_start,
process_full_requirement)`. Fields constant within one cache lifetime need
not be repeated in the key; every varying field read by the query is present
in the exact key above.

Values contain every aggregate record, its ordered external start and exit,
all two class-mask words, all three loop-mask words, and the unknown target
start where applicable. Downstream reads endpoints for the next seam and all
five masks for disjointness, mandatory-boundary tests, suffix dedup, and
terminal completion.

## Corrected-schema obligations

1. Initialization: each cache is empty at process start or explicit outer
   reset, so the first key occurrence executes the complete query.
2. Expansion closure: the miss path iterates exactly the same catalogue and
   endpoint loops as an uncached call and stores the complete output vector.
3. Prune preservation: equal keys, together with the immutable process
   constants, induce equal query languages. Substitution therefore preserves
   every continuation, not merely existence.
4. Acceptance: every consumer iterates the returned vector and applies the
   same downstream predicates to a hit and a miss.

## Composition

The cache is populated only after RD-P06 seam equality and internal RD-P07
support checks have formed final query records. Later RD-P07, RD-P10,
RD-P11, and RD-P12 predicates operate on the full returned records. Cache
clearing discards reusable computation only; it cannot discard a search
carrier. RD-P15 is downstream and therefore sees identical witness languages
on hits and misses.
