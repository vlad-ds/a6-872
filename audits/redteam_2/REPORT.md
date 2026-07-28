# Red-team round 2 report

Date: 2026-07-28

Repository:
`/Users/vladgheorghe/code/unsolved_problems/superperm_n6`

The principal immutable target was the final-cell archive:

```text
incoming/releases/l3_s3_final_release.zip
sha256 cd6123aec6c97bbe4734c6fbecdbd749e7c0d5c35836ea1731d35dea5c8a551d
```

## Executive verdicts

| Claim or artifact | Verdict |
|---|---|
| Correct beta-zero envelope for `(1,3), s=3, j=1, x=0` | **SIGN**: exactly `|L_A| in {2,3,4} x d_A in {0,1,2,3,4}` |
| Final archive's complete beta-zero zero | **SIGN** |
| Whole final cell | **SIGN**, conditional on the already accepted external beta-one certificate, H2-prime, and canonical-suffices |
| `solb/certify_solb11_s3_r4_d4_kernel_join.py` | **REJECT**: it searches a cyclic route with a fictitious weight-four seam, not the target x=0 open path |
| Exact `root16/profile-e3/r4-d4` Hall shard | **SIGN** at proof level after independently checked normalization and fresh DRAT/LRAT replay |
| A finalized Hall-shard receipt | **NO SIGN**: none existed; the latest finalizer attempt ended mid-check |
| Four previously unsigned cells | two repaired; two remain evidence/provenance gaps; no new mathematical branch gap found |
| Published `T2_d5 = 96` counter | **FALSE**: 92 two-loop records plus the four one-loop `S2_d0` records |
| Effect of that false counter on its zero | Safe: the search used a strict superset |
| `scope:canonical-suffices` as mathematics | **SIGN**, conditional on the prior all-object rung and a semantically complete fixed-level partition |
| `ledger validate` as evidence for that theorem or partition | **REJECT** |
| Global `a(6)=872` as a referee-grade certificate | **NO SIGN YET**: the last cell now survives red-team, but two requested earlier cells and other L-tier rows still carry evidence debt |

## 1. The final cell

### 1.1 Envelope completeness

For beta zero:

```text
v = 27
Delta = 12
kappa = 24
B = 25
B-kappa = 1
sum_H (|L_H|-1) = 3
```

There is exactly one two-block tree component `A`, and removing it leaves 23
one-block components in the prefix, middle, and suffix regions.

The lower endpoint is sound.  If `A` were a singleton loop, its two pieces
are cyclic intervals and all other one-block trees are interval macros by
H2-prime.  All 25 blocks would therefore form an interval-macro chain of
exposed budget

```text
12 + 5(25-24) = 17,
```

but `M(17)=24<25`.  Hence `|L_A|>=2`.

The forest surplus identity gives `|L_A|<=4`.  If `d_A>=5`, the 23 clean
components have total deficiency at most seven and must fit in three chains,
but `F_3(7)=21<23`; `F_3(8)=24`, so the exact cutoff is `d_A<=4`.

Thus the envelope is exactly:

```text
|L_A| = 2,3,4
d_A   = 0,1,2,3,4
```

No positive-deficiency, improper-transition, proper-only, nonempty-region,
or cyclic-seam premise is used.  The checker
`audits/redteam_2/check_l3_s3_envelope.py` independently reproduces the
arithmetic and the exhaustive forest shapes.

### 1.2 Catalogue completeness

Independent selected-incidence enumeration reproduced every catalogue
cardinality:

| `|L_A|` | d=0 | d=1 | d=2 | d=3 | d=4 |
|---:|---:|---:|---:|---:|---:|
| 2 | 135 | 224 | 242 | 212 | 155 |
| 3 | 3,640 | 6,202 | 6,842 | 6,130 | 4,732 |
| 4 | 85,500 | 148,376 | 167,494 | 153,688 | 122,372 |

The new four-loop, deficiency-four count matched after independently
enumerating 9,059,016 incidence trees and 1,383,988,158 path-search nodes.
The archive uses a different canonical-removable-leaf generator.

All 705,944 shipped records were also parsed independently.  Every record:

- is unique;
- has four in-range ports and normalized first entry;
- has exactly `4|L_A|+1-d_A` class bits and `|L_A|` loop bits;
- has no out-of-range mask bits; and
- contains the incidences of both block starts.

Fresh source regeneration matched exact **set equality** for all ten two- and
three-loop catalogues.  Four-loop d=0..3 agree with the independently held
s=4 release; the independent d=4 count agrees with the final archive.

One historical defect was caught before release.  The first incoming
clean-room enumerator rejected a legal one-permutation maximal arc.  It
produced:

```text
d=0..4: 135,192,192,156,105
```

instead of:

```text
d=0..4: 135,224,242,212,155.
```

The omissions were `0,32,50,56,50`.  The current source and immutable final
archive accept those arcs, so this defect did not enter the certificate.
`audits/redteam_2/check_l3_s3_catalogue.py` freezes a concrete omitted witness
and reproduces both vectors.

### 1.3 Layouts and global join

An independently compiled layout enumerator reproduced:

```text
d_A=0..4: 1164, 585, 240, 75, 18
```

The release search is a linear open route:

```text
prefix -W3- A0 -W3- middle -W3- A1 -W3- suffix
```

It has no closing seam.  Empty prefix/suffix regions are allowed when legal;
an empty middle is accepted exactly when the direct `A0.exit -> A1.entry`
weight is three.  The anomaly catalogue contains proper and improper
weight-two transitions and takes only a global S6 normalization, with no
reversal quotient.

For `|L_A|=2,3`, hidden clean-component decoration is discarded: smaller
masks and fewer loop constraints enlarge the searched universe, so this is a
safe relaxation.  For `|L_A|=4`, the anomaly consumes all surplus, the 23
clean components are singletons, and imposing the exact 120-class complement
is justified.

The immutable ledger is:

```text
15 branches
705,944 anomalous records
250,666,902 record/layout configurations
2,795 class/loop-disjoint side pairs
0 residuals
```

Coverage and replay evidence:

- all 1,658 original shard intervals are contiguous and cover every record;
- all per-shard receipt-line hashes match;
- all 154 original shards with nonzero side-pair counts were rebuilt and
  replayed from source: all 2,795 pairs, zero residuals;
- a fresh alternate-sharding run completed all 1,419 jobs in 319.83 seconds,
  reproduced all 15 branch aggregates, and returned zero residuals;
- its regenerated `search_shards.csv` SHA-256 is
  `b890112c880b5e664bf2b9762166463a818402d4f4479c70dd22255759a5d984`,
  byte-identical to the archive's independently frozen replay ledger.

A separate clean-room exact-mask engine also completed the hardest
four-loop/d=4 sector with zero candidates.  From 300 weak layouts and 13,500
resource splits, capacity rejected 13,482 and exact endpoint placement
rejected the remaining 18 before any complement candidate.  Its anomaly
catalogue independently contained 122,372 records.  The result JSON SHA-256
is `ab5142c73dda50a05204efac5339a7ea7e219e5da2bf4f0f30049cc1a1552987`;
the compiled source snapshot was
`c6394f2248c0ef5270e131352ac3d4b2c12cc1a239d5170015de1b85ad89d842`.
Because that live clean-room source subsequently evolved, I treat this as
corroboration rather than the archive's binding evidence.

`audits/redteam_2/check_l3_s3_final_release.py` independently checks safe ZIP
structure, all 422 member hashes, all records, exact fifteen-branch coverage,
both shard partitions, nonempty loaders, and the absence of a weight-four
join.

### 1.4 Defects and boundaries

The archive has a portability defect.  Its C++ sources use the GNU-only
`<bits/stdc++.h>`, so the advertised source audit/replay commands fail under
Apple libc++.  The shipped `verify_release.py` passes because it checks frozen
artifacts and does not compile or rerun the source.  With a compatibility
include path, the unmodified sources compile and every source-backed audit
above passes.  This is not a mathematical defect, but the bare verifier must
not be described as a source replay.

`src/verify_l3_s3_reduction.py` and the old `wip:l3-s3-reduction` prose retain
the stale bound `|L_A|<=3`.  The correct bound is four, and the final archive
does include all five four-loop branches.  This is documentation drift, not a
missing sector.

## 2. A separate proposed checker searches the wrong geometry

`solb/certify_solb11_s3_r4_d4_kernel_join.py`, audited at SHA-256

```text
437fb9e9cf36ffd6b779391f453959f91a02f6cdd56e7da0ca7822b12d8b381e
```

targets x=0 but requires:

```text
C0-W3-A0-W3-C1-W3-A1-W3-C2-W4-C0.
```

For the campaign identity

```text
x = sum_b (w_b-3),
```

x=0 has 24 real weight-three boundaries on an **open** route and no
`C2->C0` edge.  The weight-four predicate is therefore strict
under-generation, whether interpreted as a physical x=1 boundary or as an
unsupported artificial endpoint condition.

The checker would also publish a zero after an empty target iterator.  A live
probe shows the current iterator is nonempty, so that is hardening rather
than the present false zero.  No final-cell composer or archive imports this
checker; blast radius is zero.  The durable analysis is in
`audits/redteam_2/s3_kernel_join_scope_defect.md`.

The separate Hall gate does not share this geometry bug.  Independent clause
normalization removed 5,400 repeated literal occurrences and dropped 15,120
tautological clauses, producing a conjunction-equivalent
550,587-variable/2,636,328-clause formula.  Independent Python and Node
streams agreed exactly, and fresh DRAT-to-LRAT replay returned both
`s VERIFIED` and `c VERIFIED`.

That proves only `root16/profile-e3/r4-d4`.  No finalized receipt existed; a
later attempt ended mid-check under the disk guard, and the prospective
receipt does not bind its finalizer source.  It explicitly does not certify
the whole r4,d4 sector, beta-zero branch, or cell.

## 3. The four previously unsigned cells

### `(3,1,2,3,3,0)`

The beta-one scratch gap is repaired.  A reconstructed package partitions all
140,480 completion identities, isolates all 13,424 beta-one identities in
1,678 groups, and replays all 13,424 transcripts through two closure engines.
The independent review returns `SIGN_BETA1_BRANCH`; durable receipts live
under `replay_2/beta1_review/`.

The whole cell is still not certificate-signable.  The beta-zero
`h=3, J_good=1` kill is a claimed direct sweep of 182,460 overlays, but no
source directory, receipt, or second replay is archived.  Other beta-zero
branches have analytic or replayed coverage.  I found no omitted mathematical
branch or counterexample: this is an evidence gap around one load-bearing
finite sweep, not a demonstrated mathematical gap.  The ledger wording that
the cell closed “by theorem rather than search” is too strong.

### `(2,2,3,7,2,0)`

The missing 211 source shards make the producer merge unreplayable.  The
frozen 547,754-row HKKH database is nevertheless exact-length, sorted,
unique, and every row satisfies independently reconstructed invariants.
Fresh catalogues contained 7,194,960 records across 143 categories; all six
archived zero branches were rerun from nonempty ranges and reproduced zero,
and the HKKH case counts `9880,753,45,3` reproduced.

No wrong counter or missing mathematical branch was found.  This remains a
provenance/evidence gap because the 211 producer inputs are absent.  I do not
sign reproducibility of the merge or the unfinished 74,595,600-case full
scan.

### `(1,3,1,14,1,0)`

The archive is now present at SHA-256
`49a603a487f58099f64bd5acccaf85196d62d9772c919e89b4139f1d8930b3ad`.
Its hashes and verifier pass, and a fresh full source execution reproduced
84 chain specifications, 112,922 raw templates, 63,782 external records, 968
kernels, 609,987 layouts, and zero complement matches.

I sign the **canonical** cell zero.  I do not sign the release's stronger
metric/all-object label: its repeated-component reduction invokes the
skip-free one-block lemma whose established safe form is H2-prime,
canonical-only.  Canonical-suffices is enough for the rung.

### `(1,3,2,13,1,0)`

The v2 archive is now present at SHA-256
`bcd08f010c36982536d306a6e238e1dcb48743e62abfcd3a2dd7f026d4bacd73`.
Internal verification passed; fresh source execution reproduced every T2/U2
branch and whole-cell zero.  Independent catalogue counts agree at every
deficiency, including the extra d=5 calibration.

I sign this canonical cell zero.  The prior problem was a missing archive,
not a mathematical gap.

## 4. Third false published counter

Both the original and v2 s1/j2 archives label `T2_d5` as 96 records:

```text
original SHA d60e93782109240d2042b131ae368d285ee4f36ab666e9e616cc2a5db76cf564
v2       SHA 68161b1770f21e51d1a7303a629fac485061ab9828fd641b98cad6a93ef48037
```

Direct loop-mask parsing gives:

```text
92 records with two loops
 4 records with one loop
```

The four one-loop records are exactly the separately published `S2_d0`
catalogue.  Therefore the taxonomy counter `T2_d5=96` is false; the correct
T2 count is 92.  The downstream zero used all 96 records, so it searched a
strict superset and the zero survives.  The recut preserved the bad counter.

The reproducer is `audits/redteam_2/check_t2_d5_counter.py`.

## 5. Canonical-suffices

The mathematical induction survives the harder audit.

Suppose the prior rung proves the all-object bound `a(6)>=L`, and the next
rung seeks to exclude length `L`.  Any hypothetical cover of length at most
`L` has length exactly `L`.  Replacing it by its first-occurrence
representative cannot increase length; the prior lower bound prevents it from
becoming shorter, so it remains at length `L` and is canonical.  Confinement
and a semantically complete fixed-level partition place it in the union of
the canonical cells at that level.  If every such cell is dead, contradiction.

The representative need not stay in the original cell; only completeness of
the **union** matters.  The theorem is therefore sound conditional on:

1. the previous rung being an all-object lower bound;
2. trimming/first-occurrence normalization;
3. confinement; and
4. the semantic completeness and disjoint accounting of the fixed-level cell
   partition.

The ledger validator is not evidence for items 3–4 or for the scope bridge.
`audits/redteam_2/check_canonical_ledger_semantics.py` shows that all of these
semantically destructive in-memory mutations still validate:

- remove `scope:canonical-suffices` from the rung dependency list;
- retag every canonical-only class as all-object;
- mark a counted cell class open; and
- redistribute counts between cell classes while preserving the total.

The current baseline still says `125 rows, 0 problems`.  The validator checks
schema, dependency existence, tags, and scalar totals; it does not prove the
semantic partition or theorem.

## 6. Additional binding hazard

`table:mass15-covers` still describes and authenticates the semantically
wrong v1 database:

```text
v1 e0bdcdd3e55bbe62d79e45365168d893f425ca5ace4d8b7a1e73cfe4b75f9f61
```

Current consumers inspected here pin repaired v2:

```text
v2 17e63fc2f7f456beadbe1c7cae3a71e7e55140bf2f77305d578451b7bded9101
receipt f6af34fc42e151890426df4682c5776970e41015714ba033c4f85a755f0f6c18
```

The final-cell release does not consume either database.  Any future closure
citing only the ledger row or v1 hash should be rejected.  See
`audits/redteam_2/mass15_binding_and_s3_empty_universe_audit.md`.

## Commands and checks run

Representative commands, all from the repository root unless noted:

```sh
shasum -a 256 incoming/releases/l3_s3_final_release.zip
zipinfo -1 incoming/releases/l3_s3_final_release.zip
shasum -a 256 -c CHECKSUMS.sha256
python3 verify_release.py

CPLUS_INCLUDE_PATH=/tmp/redteam2_cppshim python3 audit/run_layout_audit.py
CPLUS_INCLUDE_PATH=/tmp/redteam2_cppshim python3 audit/verify_tu_catalogue_sets.py
CPLUS_INCLUDE_PATH=/tmp/redteam2_cppshim \
  python3 audit/replay_load_bearing.py --workers 8
CPLUS_INCLUDE_PATH=/tmp/redteam2_cppshim \
  python3 run_all.py --workers 8 --step 500 --timeout 900 \
  --output redteam_full_replay

.venv/bin/python audits/redteam_2/check_l3_s3_envelope.py
.venv/bin/python audits/redteam_2/check_l3_s3_catalogue.py
.venv/bin/python audits/redteam_2/check_l3_s3_final_release.py
.venv/bin/python audits/redteam_2/check_t2_d5_counter.py
.venv/bin/python audits/redteam_2/check_t2_d5_counter.py \
  --release incoming/releases/s1_j2_x0_complete_release_v2.zip
.venv/bin/python audits/redteam_2/check_canonical_ledger_semantics.py
.venv/bin/python -m src.ledger validate
.venv/bin/python src/verify_l3_s3.py
```

Additional work included full source executions of the l3/s1 and l3/s2
releases, the independent beta-one transcript audit, fresh S3 catalogue and
branch replay, exact binary/state validation, clause-by-clause Hall-formula
normalization in two independent implementations, and fresh streamed
DRAT-to-LRAT verification.

## Durable outputs

Created or updated under `audits/redteam_2/`:

```text
REPORT.md
check_l3_s3_envelope.py
check_l3_s3_catalogue.py
check_l3_s3_final_release.py
check_t2_d5_counter.py
check_canonical_ledger_semantics.py
l3_s3_m4d4_independent_receipt.json
s3_kernel_join_scope_defect.md
mass15_binding_and_s3_empty_universe_audit.md
```

No campaign source, ledger, archive, or release artifact was modified by this
audit.

## Personal sign-off

I would personally sign the final archive's complete beta-zero obstruction
and the composed canonical last-cell zero under the named external
dependencies.  I would also sign canonical-suffices as a mathematical
fixed-level induction.

I would not sign:

- the flawed cyclic/W4 kernel-join checker;
- a finalized Hall receipt that does not exist;
- the mass15 v1 ledger binding;
- the metric/all-object scope of the l3/s1 release;
- reproducibility of the two still-missing producer/sweep archives;
- ledger validation as proof of semantic completeness; or
- the global `a(6)=872` certificate until the remaining evidence debts are
  cleared, despite finding no new mathematical counterexample to the lower
  bound.
