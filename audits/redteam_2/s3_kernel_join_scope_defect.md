# Blocking defect: the s3 x=0 kernel join forces an x=1 seam

Date: 2026-07-28

Audited checker SHA-256:
`437fb9e9cf36ffd6b779391f453959f91a02f6cdd56e7da0ca7822b12d8b381e`
(20,560 bytes).

## Verdict

`solb/certify_solb11_s3_r4_d4_kernel_join.py` cannot certify the sector it
names.  It claims the target cell
`(e,l,s,j,x)=(1,3,3,1,0)` but restricts the route to a physical weight-4
block boundary.  The campaign's proved coordinate identity says

```text
x = sum_b (w_b - 3) over every maximal-block boundary,
```

so `x=0` is equivalent to every such boundary having weight exactly 3.  A
physical weight-4 boundary contributes one to `x`; it is x=1 geometry.

This is not a harmless relaxation.  The checker searches the wrong universe,
and a zero from it says nothing about the claimed x=0 r4,d4 sector.

## Exact contradiction

The checker identifies its target as x=0 at lines 2-4 and again in the
receipt at lines 516-525.  But:

* lines 9-14 say to cut at the "unique weight-four separator";
* line 12 gives the route
  `C0-w3-A0-w3-C1-w3-A1-w3-C2-w4-C0`;
* lines 411-413 reject every candidate unless
  `weight(record2["exit"], record0["start"]) == 4`;
* receipt lines 527-531 publish the same "unique physical weight-four
  separator" normalization.

The contradictory identity is recorded at `docs/MATH.md` lines 5149-5167,
especially:

```text
x = sum_b (w_b - 3)
x = 0 iff every maximal-block boundary has weight exactly 3.
```

The actual x=0 route is the **linear** open path

```text
C0-w3-A0-w3-C1-w3-A1-w3-C2
```

with unconstrained global endpoints.  There are 25 blocks and 24 real
boundaries, all weight 3.  The checker turns the two endpoints into a cyclic
`C2-w4-C0` seam.  If that seam is interpreted as the "physical separator"
the checker calls it, it directly contradicts x=0.  If it is instead treated
as an artificial closure edge outside the x sum, requiring its endpoint
weight to equal four is still an extra condition with no target theorem.
Either reading strictly under-generates the claimed open-path universe.

The likely source of the error is visible in its dependency: it imports clean
chain machinery from
`pro/theorems/s4_j2_maxsplit_release/five_hole_j1_obstruction.py`.  That
source's lines 2-7 explicitly target
`(e,l,s,j,x,beta)=(2,2,5,1,1,0)` and legitimately have one weight-4
separator.  Reusing the chain primitives is fine; reusing that route geometry
for x=0 is not.

## Further completeness hazards

Even after removing the weight-4 restriction, the current program is not a
closure checker:

* It cyclically normalizes by cutting at a separator that does not exist at
  x=0.  The x=0 route has physical endpoints; they cannot be replaced by a
  fictitious closing seam without a separate exact endpoint theorem.
* It would accept an empty target kernel iterator as UNSAT: `exact_search`
  returns `witness=None` on exhaustion (lines 461-466) and line 513 makes that
  alone the definition of `complete`.  Only the different r2,d0 calibration
  has a pinned positive census.  A live probe proves the current r4,d4
  enumerator is nonempty, so this third point is hardening rather than the
  present mathematical failure.

An initially suspicious condition does survive audit: all three clean slots
are indeed forced nonempty.  If one were empty, 23 clean singleton
components of total deficiency eight would have to fit in two chains, but
the exact capacity table gives
`F_2(8) = max_a(M(a)+M(8-a)) = 20 < 23`.  The checker uses unrestricted
mode `u` for the three clean chains.  This condition is not part of the
blocking defect.

## Current blast radius

At inspection time:

* no receipt from this kernel join existed;
* no composer or final closure imported its module or schema; only its own
  test imported it;
* the separate split-sector DRAT finalizer did not import this checker;
* the DRAT finalizer's prospective receipt explicitly allows only an exact
  `root16/profile-e3/r4-d4` shard negative and sets both
  `negative_full_sector_claim_allowed` and
  `negative_beta0_branch_claim_allowed` to false.

Thus the defect is fatal to this proposed whole-r4,d4 finite checker but has
not yet contaminated a durable cell verdict.  The Hall/DRAT work remains a
separate narrow shard certificate and cannot fill the resulting global
sector gap.  Its Hall construction uses 24 weight-3 joins plus one
entry/exit dummy for an open path, so it does not share the fictitious
weight-4 closure mismatch.

The narrow Hall result itself survived a direct proof check.  Streaming
`core_proof_b06d88b9366e3d3fa141a2586fff02d9379115501a41a65fc23c747a54152c0b.drat.gz`
into `drat-trim` against the strict 550,587-variable / 2,651,448-clause CNF
read 6,922,582 proof bytes, detected the empty clause, and returned
`s VERIFIED` (224,328 input clauses in the core, 161,978 of 184,423 lemmas,
zero RAT lemmas).  This confirms the narrow root/profile shard, not the
kernel join's claimed global sector.

The first stronger-finalizer diagnostic failed closed:
`diagnostic_lrat.log` ends with
`FAILED: multiple literals unassigned in hint 43885: -3859 -3859`,
`Verification incomplete`, and `c NOT VERIFIED`.  That is not the final
mathematical status of the narrow shard.  A later normalized replay removed
5,400 repeated literal occurrences and dropped 15,120 tautological clauses,
turning the raw 2,651,448-clause formula into an equivalent 2,636,328-clause
formula.  Independent Python and Node clause-stream audits reproduced that
normalization exactly, with no retained-clause mismatch.  Fresh streamed
DRAT-to-LRAT replay then returned `s VERIFIED` and `c VERIFIED`.  I therefore
sign the exact `root16/profile-e3/r4-d4` Hall-shard UNSAT.

No finalized receipt existed at the last scan.  The successful normalized
logs predate the current finalizer source and remain diagnostics rather than
receipt-bound transcripts; a later finalizer attempt ended mid-check, below
the finalizer's disk-space preflight threshold.  The prospective receipt also
does not bind the finalizer source itself.  Thus I do not sign a completed
campaign receipt, and the proved scope remains only that one root/profile
shard—not the whole `(r,d)=(4,4)` sector, beta-zero branch, or cell.

The repository-wide dependency check was:

```sh
rg -n \
  "certify_solb11_s3_r4_d4_kernel_join|solb11-s3-r4-d4-kernel-first-join-v1|UNSAT for corrected s3 beta0 sector r4_d4|r4_d4.*kernel" \
  . --glob '!*.pyc' --glob '!*.cnf' --glob '!*.drat' --glob '!*.gz' --glob '!*.xz'
```

It found only the checker, its test, and the red-team note; no importing
closure path.
