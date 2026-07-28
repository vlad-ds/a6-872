# PRUNE CERTIFICATE — RD-P18-JOB-SHARD-COVER

Verdict: CERTIFIED

Category: DIRECT

Owners: all six Risk-D owner rows

## Exact frozen sites: job constructors and aggregators

Packed l2 s1 archive:

- member `s1_j2_x0_complete_release_v2/run_matrix.py`, module-level plan
  construction and execution, lines 4-30. Lines 12-21 construct three jobs
  for each of the 20 exact viable T/S deficiency pairs; lines 23-28 execute
  in plan order and mark a row zero only for status 0 plus a `ZERO` prefix.
- member `s1_j2_x0_complete_release_v2/verify_release.py`, matrix coverage
  verification, lines 24-55. It requires 60 rows, parses every result,
  reconstructs the 20-pair domain, proves all three role sets equal that
  domain, and aggregates all 60 rows.

Packed l2 s2 archive:

- member `s2_j2_x0_complete_release/src/build_receipts.py`, functions
  `parse` and `add` plus exact SS, TS, ST, TT, US, and SU job construction,
  lines 10-53;
- member `s2_j2_x0_complete_release/verify_release.py`, functions `nrec`
  and `expect` plus the exact receipt reconstruction, lines 18-68. It
  requires 579 unique names, checks every branch, deficiency, kind, pattern,
  and half-open H/K interval, requires a `ZERO` line, empties the expected
  name map, and checks exact branch and aggregate totals.

S1 twocolour:

- `pro/theorems/s1_j2_two_colour_release/run_two_colour_all.py`, objects
  `LOGICAL`, `jobs`, `worker`, and `main`, lines 12-58. It constructs 24
  logical branches and 34 jobs; only the two named `(0,0)` orientations are
  split, by all residues modulo 4 or modulo 8.
- `pro/theorems/s1_j2_two_colour_release/verify_release.py`, constants and
  `main`, lines 7-36 and 60-95. It requires the exact 24-key set, 34 jobs,
  every aggregate `all_zero`, and zero one-colour and twocolour residuals.

S2 twocolour:

- `pro/theorems/s2_j2_x1_release/run_complete.py`, functions `run_small`,
  `run_sharded`, and `main`, lines 10-38. `run_sharded` maps every geometry
  residue in `range(200)` and each child runs all 200 H residues. It requires
  200 parsed `done` records, 200 zero `SUB` records, and `BATCH result 0`.
  `main` covers exactly branches `(0,3)`, `(3,0)`, `(0,1)`, `(1,0)`, and
  `(0,0)`, with 40,000 subshards in each sharded branch.

S3 twocolour:

- `pro/theorems/s3_j2_x1_release/run_all.py`, `CASES`, `job`, and `main`,
  lines 6-44. The exact index domains are `range(720)` for `(0,0)` and
  `(0,1)`, and `range(3246)` for `(1,0)`. Each job is the singleton interval
  `[i,i+1)` and fails on nonzero status, `FOUND`, absent `ZERO`, or malformed
  counters.

S4 twocolour:

- `pro/theorems/s4_j2_maxsplit_release/run_all.py`, functions `call`,
  `parse_zero`, and `main`, lines 8-61. The exact intervals are `[0,720)` for
  `(0,0)`; `[0,650)`, `[650,700)`, and `[700,720)` for `(0,1)`; and
  `[0,1000)`, `[1000,2000)`, `[2000,3000)`, and `[3000,3246)` for `(1,0)`.
  `call` is fail-closed, `parse_zero` requires the full marker, and lines
  54-58 aggregate and check all parts.

## Exact partition predicate, order, and ties

Each site maps an integer index or exact branch tuple to one job. Half-open
intervals have literal endpoints above. Modulo partitions use every residue
from zero through modulus minus one. A child is accepted only under the
exact status and marker tests at its named site. Job ordering and concurrent
completion order are irrelevant because the aggregate is keyed by the
explicit branch/index identity. There is no extremal job, duplicate
representative, or tie.

## Full incoming state and all downstream reads

The partition carrier is
`(owner, deficiency_pair, kernel_kind_pair, pattern_set, case_or_geometry_id,
outer_kernel_begin, outer_kernel_end, inner_kernel_begin,
inner_kernel_end_or_residue, job_name, process_status, stdout_marker,
parsed_counters)`. Aggregators read every branch and interval field needed
to reconstruct the domain, every explicit identity used to detect absence
or duplication, and the ZERO/FOUND status and counters used by the release
verifier.

## Corrected-schema obligations

1. Initialization: each named constructor forms its job domain from an exact
   frozen case table, catalogue count, or literal complete integer range.
2. Expansion closure: list construction, half-open stepping, or complete
   residue iteration assigns every domain point to a job. The listed
   intervals are disjoint and their union is the declared domain.
3. Prune preservation: partitioning changes only ownership of a raw search
   point. No point is omitted, and fail-closed parsing prevents a missing or
   malformed child from being substituted for ZERO.
4. Acceptance: the release-level ZERO predicate is reached only after the
   exact expected job identities are present and every child is parsed as
   zero.

## Composition

RD-P15 may terminate a child after a witness, but the job wrappers convert
that event to a nonzero or non-zero result, so it cannot enter the global
ZERO aggregate. Search caches are cleared only inside an already assigned
job and do not affect the job domain. The domain is defined by the named
constructors and catalogue sizes, not by observing which child outputs
happen to exist.
