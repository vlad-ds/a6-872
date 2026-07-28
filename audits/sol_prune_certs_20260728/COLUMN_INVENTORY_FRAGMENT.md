# COLUMN INVENTORY FRAGMENT — `(2,2), j=2`, S3–S8

**Owner:** `cellclass:d4-l2j2-column`  
**Audit rule:** family-local fail-stop. After a FAILED site, later sites in that
family are inventory-listed but were not certified or used to rehabilitate the
family.

## Failed certificates first

| Cell | Production site | Certificate | Status |
|---|---|---|---|
| S3 | HKKH residual producer rejects any case containing an empty chronological region before expansion | `certificates/P1-S3-EMPTY-REGION-DROP.md` | **FAILED; S3 family stopped** |
| S4 | one-colour/full fixed-width consumer misreads variable-arity positional case rows | `certificates/P1-S4-CASE-ARITY-STREAM-DROP.md` | **FAILED; S4 family stopped** |
| S5 | full/full relaxation maps empty outer `pre`, and HKKH empty outer `post`, to no carrier | `certificates/P1-S5-FULLFULL-OUTER-EMPTY-DROP.md` | **FAILED; S5 family stopped** |
| S6 | full/full candidate relaxation has the same empty-outer loss; exact second stage cannot restore absent `(hi,ci)` | `certificates/P1-S6-FULLFULL-OUTER-EMPTY-DROP.md` | **FAILED; S6 family stopped** |

## Sites not continued after fail-stop

These are explicit inventory entries, not implicit omissions. They carry no
positive verdict and no tier consequence.

### S3 — NOT CONTINUED

After `P1-S3-EMPTY-REGION-DROP`, no later prune in the S3 release was
certified. This includes all deduplication, invariant, bound, early-stop, and
symmetry sites in:

```text
exact_beta1_d1.py
s3_all_def_full_hkkh_range.cpp
one_colour_d3_r1.cpp
exact_one_d1_threeblock.py
one_colour_full_fast.cpp
s3_fd_d1_exactH_collect.cpp
s3_all_fd_transferfree.cpp
merge_rev_complete_fixed.py
collect_empty_s3.cpp
forest_total1_rev.cpp
collect_rich_s3_fast.cpp
exact_forest_generic.cpp
collect_one_d1_states.cpp
beta1_full_relax.cpp
exact_forest_s3_11.cpp
beta1_d1_collect.cpp
fullfull_exact_candidates.cpp
beta1_d1_relax.cpp
```

The shared catalogue/geometry helpers in that archive are likewise not
credited to S3.

### S4 — NOT CONTINUED

After `P1-S4-CASE-ARITY-STREAM-DROP`, no later S4 prune was certified,
including sites in:

```text
s5_s7_full_def_search.cpp
one_colour_full_s5.cpp
beta1_relax_s5.cpp
beta1_d1_relax.cpp
collect_rich_s4.cpp
deffull_all.cpp
fullfull_relaxed_scan_s5.cpp
fullfull_exact_candidates.cpp
collect_s4_11_empty.cpp
exact_forest_s4_11.cpp
beta1_empty_search.py
verify_reversal.py
```

The shared catalogue/geometry helpers in that archive are not credited to S4.

### S5 — NOT CONTINUED

After `P1-S5-FULLFULL-OUTER-EMPTY-DROP`, all remaining S5 sites are
uncertified, including:

```text
s5_s7_full_def_search.cpp
s5_def_full_hkkh_shard.cpp
beta1_relax_s5.cpp
beta1_d1_relax.cpp
one_colour_full_s5.cpp
collect_one_s5.cpp
collect_rich_s5.cpp
exact_forest_s5_11.cpp
forest_total3_relax.cpp
verify_one_colour_onehole.py
```

This explicitly includes rich-state dedup, selected-incidence forest
invariants, recursive resource cutoffs, direct witness stops, and reversal
dispatch. Shared G2 certificates below apply only to the live S7/S8 families.

### S6 — NOT CONTINUED

After `P1-S6-FULLFULL-OUTER-EMPTY-DROP`, all remaining S6 sites are
uncertified, including:

```text
fullfull_exact_candidates.cpp
s7_full_def_search.cpp
def_full_hkkh_shard.cpp
beta1_relax.cpp
one_colour_full.cpp
collect_rich_states.cpp
exact_forest_completion.cpp
verify_reversal.py
```

This includes candidate-cache reuse, mandatory-support filters, rich-state
dedup, root-pair filters, exact-forest invariants, recursive coverage/resource
bounds, and acceptance early termination. None is used to cure the failed
candidate frontier.

## Certified shared S7/S8 sites

| ID | Production prune site | Certificate | Status |
|---|---|---|---|
| G2-P01A | additive chain-deficiency budget, strict `>` rejection | `certificates/G2-P01A-CHAIN-BUDGET.md` | CERTIFIED |
| G2-P01B | clean-chain class/loop collision rejection | `certificates/G2-P01B-CHAIN-DISJOINT.md` | CERTIFIED |
| G2-P01C | anomaly-adjacent four-full endpoint-mode filter | `certificates/G2-P01C-ENDPOINT-MODE.md` | CERTIFIED |
| G2-P02A | exact residual `(remaining deficiency,components)==(0,0)` gate | `certificates/G2-P02A-LAYOUT-RESIDUAL.md` | CERTIFIED |
| G2-P02B | exact `if ls` empty-fiber omission in `s7_j2_x0_release.zip::s7_j2_x0_release/s7_j2_geometry.py:36-45,59-67` and `s8_j2_x0_release.zip::s8_j2_x0_release/s8_j2_geometry.py:36-45,59-67` | `certificates/G2-P02B-NO-LAYOUT-GEOMETRY.md` | CERTIFIED |
| G2-P03 | complete transformed macro-chain identity dedup | `certificates/G2-P03-RECORD-IDENTITY.md` | CERTIFIED |
| G2-P04 | exact `(B,L,mode)` category interning | `certificates/G2-P04-CATEGORY-INTERN.md` | CERTIFIED |
| G2-P05A | `beta=j` universal capacity bound | `certificates/G2-P05A-BETA-J-CAPACITY.md` | CERTIFIED |
| G2-P05B | `beta=j-1` safe-capacity maximum and strict comparison | `certificates/G2-P05B-BETA-JMINUS1-CAPACITY.md` | CERTIFIED |
| G2-P06 | first-state relabel quotient | `certificates/G2-P06-FIRST-STATE-QUOTIENT.md` | CERTIFIED, O7 |
| G2-P07 | exact three-word domain at `s7_j2_x0_release.zip::s7_j2_x0_release/s7_j2_geometry.py:7,36-45` and `s8_j2_x0_release.zip::s8_j2_x0_release/s8_j2_geometry.py:7,36-45`; H/K quotient from six words | `certificates/G2-P07-COLOR-QUOTIENT.md` | CERTIFIED, O7 |
| G2-P08A | reversal anti-isometry/incidence bijection | `certificates/G2-P08A-REVERSAL-ANTIISOMETRY.md` | CERTIFIED, O7 |
| G2-P08B | reversal word/full-colour branch map; HKKH fixed branch retained | `certificates/G2-P08B-REVERSAL-BRANCH-MAP.md` | CERTIFIED, O7 |
| G2-P09A | S7 positive-witness early termination | `certificates/G2-P09A-S7-FOUND-EARLY.md` | CERTIFIED |
| G2-P09B | S8 positive-witness early termination | `certificates/G2-P09B-S8-FOUND-EARLY.md` | CERTIFIED |

## Certified S7-only sites

| ID | Production prune site | Certificate | Status |
|---|---|---|---|
| S7-P10A | exact pre/post/between/unknown weight and record-disjointness filters | `certificates/S7-P10A-QUERY-WEIGHT-FILTERS.md` | CERTIFIED |
| S7-P10B | positional empty-region identity, including empty outer regions | `certificates/S7-P10B-EMPTY-REGION-IDENTITY.md` | CERTIFIED |
| S7-P11A | exact 720-state full-kernel enumeration | `certificates/S7-P11A-FULL-KERNEL-ENUMERATION.md` | CERTIFIED |
| S7-P11B | mandatory full boundary-loop support and monotone disjointness | `certificates/S7-P11B-FULL-SUPPORT-DISJOINT.md` | CERTIFIED |
| S7-P12 | exact five-field query-cache substitution | `certificates/S7-P12-QUERY-CACHE.md` | CERTIFIED |
| S7-P13 | transfer-free full/deficient loop/start/omega invariant | `certificates/S7-P13-FULL-DEFICIENT-R1.md` | CERTIFIED |
| S7-P14 | direct HKKH deficient/full loop/start/omega invariant | `certificates/S7-P14-DEFICIENT-FULL-R1.md` | CERTIFIED |
| S7-P15 | normalized-cut shard cover | `certificates/S7-P15-SHARD-COVER.md` | CERTIFIED |
| S7-P16 | one-component/four-slot universal safe-capacity bound | `certificates/S7-P16-ONECOLOUR-CAPACITY.md` | CERTIFIED |

## Certified S8-only sites

| ID | Production prune site | Certificate | Status |
|---|---|---|---|
| S8-P17A | exact query weight and record-disjointness filters | `certificates/S8-P17A-QUERY-WEIGHT-FILTERS.md` | CERTIFIED |
| S8-P17B | positional empty-region identity | `certificates/S8-P17B-EMPTY-REGION-IDENTITY.md` | CERTIFIED |
| S8-P17C | mandatory full support and monotone disjointness | `certificates/S8-P17C-FULL-SUPPORT-DISJOINT.md` | CERTIFIED |
| S8-P17D | exact query-cache substitution | `certificates/S8-P17D-QUERY-CACHE.md` | CERTIFIED |
| S8-P18A | clean/full class-and-loop disjointness in one-hole relaxations | `certificates/S8-P18A-CLEAN-FULL-DISJOINT.md` | CERTIFIED |
| S8-P18B | one-hole mandatory start and strict `omega>1` rejection | `certificates/S8-P18B-ONEHOLE-OMEGA.md` | CERTIFIED |
| S8-P19A | one-component/four-slot capacity bound | `certificates/S8-P19A-ONECOLOUR-CAPACITY.md` | CERTIFIED |
| S8-P19B | two-colour zero-clean-deficiency capacity bound | `certificates/S8-P19B-TWOCOLOUR-DEFICIENCY-CAPACITY.md` | CERTIFIED |
| S8-P20 | normalized-cut shard cover | `certificates/S8-P20-SHARD-COVER.md` | CERTIFIED |

## Negative inventory findings

- No dominance or antichain pass exists on an active S7/S8 production path.
- No recursive resource-bound cutoff exists on active S7/S8 paths beyond the
  certified global capacity bounds.
- `mandatory_pass` in the full search source is dead code and receives no
  proof credit.
- S8 `run_all.py` has a non-prune replay-driver defect: it reads
  `prev['all_passed']`, but the dependency output does not contain that key.
  `verify_release.py` uses a different output-comparison path. This does not
  alter a prune certificate, but it prevents treating `run_all.py` itself as a
  clean end-to-end receipt.
