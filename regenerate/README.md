# Regenerating, rather than verifying

**Full regeneration is months of CPU and is not expected of a reader.** Nothing in the
reviewer path needs it. `REVIEWER_HANDOFF.md` gets you to a verdict in 15 seconds, and
`verify/verify_all.py --tier 3` re-runs every shipped verifier in about an hour.

This file exists so that "this could be recomputed" is checkable rather than asserted. For
each class of certificate it says how the object was produced and what it cost.

**Read the "months of CPU" figure as an estimate, not a measurement.** No end-to-end
regeneration has been executed, on this machine or any other. That is recorded as a gap
(`GAPS.md` §8).

## A warning about the cost figures, which is the point of this file

**The campaign recorded work, not time.** Almost every producing run logged node counts,
state counts, orientation counts and record counts, and almost none logged wall-clock or
hardware. Where a time exists it is given below with its source. Where it does not, this
file says **"not recorded"** rather than estimating one. There are a lot of those, and we
would rather a reader see the gap than a number we invented.

Two consequences worth stating plainly:

- **Cost is not uniform across cells and does not extrapolate.** Measuring `(2,1) s=3` at
  622,185,073 states across all 1,756 cover orbits showed an earlier 8.79-billion estimate
  for that cell was 14.1 times too high, and the same measurement's `s=2` sibling cost
  1,416,575,257 states, so the `s=3` figure is not a universal per-cell cost. An earlier
  scale illustration multiplying 26 open cells by the `s=3` cost was never a justified
  forecast and is not one now.
- **Sandbox cost estimates in this campaign were routinely pessimistic.** The mass-15
  census was specified as a roughly 5.3 GB, multi-hour job; the implemented parity-aware
  generator finished in 11 seconds using about 475 MB. One replay completed a 56-orbit
  sweep in about 32 seconds that the original author had declined to claim because it
  exceeded a session timeout. Try the thing before believing it is too big.

---

## 1. The arithmetic backbone

**What it is.** The `M(B)` interval-gap chain table, the partition maxima `F_r`, both
unconditional filters, the confinement identities, `beta <= s - 1`, and the enumeration of
the 209 cells with the check that the closed classes *partition* it.

**How it was produced.** It was not produced. It is recomputed from the statements every
time, in pure Python, with no data input.

**Cost, measured here on stock macOS Python 3.9 with no virtualenv:**

```
M(B) table, F_r, filters, the cell partition   4.2 s
the last cell: (1,3) s=3 j=1 x=0               0.1 s
(1,3) s=4 j=1 x=0                              0.1 s
(1,3) s=3 reduction, incl. the withdrawn inference  0.1 s
delta=3 priced column                          1.3 s
the l=0 default defect, reproduced             0.1 s
beta <= s-1, and the incidence graph is simple 0.1 s
the defect-transfer identities, universe-wide  9.3 s
ledger structure                               0.1 s
                                              ------
verify/verify_all.py --tier 1                 15.3 s wall
```

**One deliberate shortcut.** `src/verify_d4_priced.py` re-derives `M(0..10)` by unpruned
chain enumeration, which is the 4.2 s above, and reads `M(11..14) = 17, 19, 19, 22` from
`table:M` rather than re-deriving them. `B` costs about three times more per unit in
Python, and `delta = 4` reaches `B = 14`. `delta = 3` needs `M(B)` only to `B = 9` and its
checker re-derives that outright. The dependency on `table:M` is real and is recorded as
one.

## 2. The `l = 0` stratum

**What it is.** `cellclass:l0`, 12 cells across `delta = 2, 3, 4`.

**How it was produced.** A dedicated C exhaustion, `bin_chain_excess`, ordered by defect
rather than by weight.

**Cost.** `./bin_chain_excess 6 4` returns `UNSAT nodes=789180586`. The producing run
recorded 75 s; reproduced here in **59.9 s**. Cross-validated against an independent
engine, `bin_fast_excess`, which agrees on every `l = 0` verdict at `delta = 1, 2, 3` with
different node counts: 3,490 against 9,310, 285,963 against 626,520, 17,496,391 against
35,325,326. Two engines, two node counts, one verdict.

The stratum is also dead by the reset theorem, search-free, which is why it is not on the
critical path.

## 3. `delta = 1`

**What it is.** 8 cells; closing them gives `a(6) >= 869`.

**How it was produced.** The `(0,1)` half by a single engine, 764,192,583 nodes, later
rebuilt from source by an auditor who reproduced all seven `n = 6` verdicts digit for
digit. That is one engine confirmed by two parties, not two engines. Our own second sweep
was killed with zero verdicts.

**Cost.** Node count above. Wall-clock: **not recorded.**

**It no longer needs the search.** The same cells are dead by proved arithmetic, `F2` via
the `A2` (`j = 0`) branch, whose finite steps are verified. Two independent routes, one of
them search-free.

## 4. `delta = 2` and `delta = 3`

**What they are.** 26 and 60 cells. Most fall to `F1`, `F2` or capacity arithmetic and cost
nothing to regenerate beyond §1.

**The expensive part is the last two `delta = 3` cells**, `(2,1) j=2 x=0` at `s = 2` and
`s = 3`, closed by exact whole-factor Euler closure.

```
s = 2   1,756 x 80 = 140,480 kernels, all UNSAT
        1,416,575,257 reachable states, 1,237,302,711 successor arcs, 0 accepting
s = 3   1,756 x 40 =  70,240 kernels, all UNSAT
          622,185,073 reachable states,   526,442,013 successor arcs, 0 accepting
```

The `s = 3` per-orbit distribution over 1,756 cover orbits is min 95,561, median 311,708.5,
mean 354,319.5176537585, max 2,138,876; orbit 0 alone costs 1,813,764 states, 5.12 times
the mean.

Receipts in the bulk manifest: `runs/solb_3/s2_j2_x0/final_cell_receipt.json` and
`runs/solb_3/s3_j2_x0_euler_closure_orbit_state_costs_receipt.json`, the latter with status
`COMPLETE_VERIFIED` and SHA-256 `57b73d1b9dd976f1f02ce1908b1b9333e9e2adefd100c617ef3998a96ed41389`.
**`math/MATH.md` §8.29.10 also names `runs/solb_3/s3_j2_x0_euler_closure_certificate_audit.json`
as binding evidence, and that file is not in the bulk manifest.** It exists in the campaign
repository but does not ship here, so a reader cannot check it. Recorded, not silently
dropped.

**Wall-clock: not recorded.** A discipline note that is worth more than a timing: the
redundant port-prefix census was stopped with 123,199 records missing and explicitly
flagged `STOPPED_REDUNDANT_NON_CLAIMING` with
`partial_port_census_is_not_used_as_a_negative = true`. Partial work was not used as
evidence.

## 5. `delta = 4`, the `(2,2) j=2 x=0` column

**What it is.** `cellclass:d4-l2j2-column`, 6 cells at `s = 8, 7, 6, 5, 4, 3`, plus
`cellclass:d4-l2s2j2-column-end` at `s = 2` and `cellclass:d4-l2s1j2-metric` at `s = 1`,
plus the `s = 9` cell carried by `cellclass:d4-delta1-exactboundary`.

**How they were produced.** One cell per round, by the same shape: two-hole, three-hole or
`F2` kills the `beta = 1, 2` branches; at `beta = 0`, `B - kappa = 2` leaves exactly two
multiplicity forms, ground out over the three chronological words `HHKK`, `HKHK`, `HKKH`
with full/full, full/deficient and deficient/full branches, the last two under
transfer-free relaxations so that a zero is conclusive. Reversal is an anti-isometry,
verified on all `720^2 = 518,400` ordered pairs and 720 incidence flags, and it maps two of
the three words onto already-empty branches.

**Recorded work, by cell:**

```
s=8   390,372,480 K-port trials
s=7   1,148,964,480 orientations across 84 shards, plus a 44,064,000-orientation HKKH branch
s=6   1,554,064 rich states, 841,756,088 root pairs, 1,757,566,330 recursive nodes, 0 completions
s=5   15,811,200 full/full tests, plus 74,905,496 forest nodes at (1,1)
s=4   50,700 layouts at (0,0), 86,778,762 nodes leaving 1,950 support-free candidates,
      11,331,360 exact orientations, 2,003,097,600 full-component orientations in the
      deficiency-1 HKKH branch, and a 72,228,727-node forest completion
s=3   21,340,800 layout/cut cases, 6,949,739,610 possible starts, 560 terminal rows,
      97 deduplicated states, 3,200,812 selected masks, 0 valid completions
s=2   385,194 two-colour cases across 579 receipted jobs, 1,814,565,766 layout/kernel cases,
      24,579,993,906 oriented second-kernel trials, 184,837,872 nodes, VISIBLE=0 in all 579
s=1   3,736,152 kernel/layout configurations and 579,780 nodes in the three-block form;
      20 viable pairs, 60 matrix jobs, 44,110,580 kernel/layout cases,
      3,382,087,602 oriented trials, 29,491,417 nodes in the two-component form
s=9   75 full/full layouts, three full/one-hole words, 1,365,120 HKKH orientations, reversal
```

**Wall-clock for any of them: not recorded.**

**What an independent replay cost.** An outside thread regenerated these from source rather
than re-running the shipped verifiers and signed all of them except `s = 3`. Its own
recorded work includes 3,382,087,602 matrix orientations for `s = 1`, 24,579,993,906 for
`s = 2`, a 1.757-billion-node `s = 6` forest, a 1.149-billion-orientation `s = 7`, and
2,605,077,560 and 3,076,933,272 selected-mask trials inside `s = 3 --full`. **Its time is
not recorded either.**

## 6. `delta = 4`, the `(3,1) j=3` family

```
s=1   7,560 four-block two-loop kernels x 10 layouts = 75,600 configurations, 0
      70 jobs, 27,615,492 cases, 150,457,152 orientations, 0
      60 jobs, 2,532,564 cases, 64,808,820 orientations, 0
      1,485 jobs (45 chronological words x 33 deficiency triples), 98,490 primary kernels,
      149,932,435 nodes, 309,539,358 orientations, 0
s=2   beta=0: 8,780 fixed-Lambda covers; the H2 packet branch 322,010 overlays, 0 feasible;
      the J_good=1 sweep 182,460 overlays, 0 residuals  (this one has no archived source)
      beta=1: 1,756 quotient cover orbits x 80 completions = 140,480 completion identities,
      splitting 127,056 at beta=0 and 13,424 at beta=1; all 17,560 groups proved
      beta-homogeneous; 13,424 UNSAT, 147,055,373 owner reachable states,
      130,914,774 successor arcs, 0 accepting
s=3   8,780 entered covers, 351,200 outer overlays reduced to 39,300 packet keys,
      giving A:20, B:0, C:20; 280 physical overlays, 56/56 A orbits zero,
      280/280 C rows zero, and the 360 / 8,160 beta=1 catalogues exact
s=4   no search: the Delta=1 exact-boundary layer kills it by counting
```

**The `s = 3` replay is the one place with real timings**, because it was rerun here in
full from source: 27 of 27 checksums, verifier byte-identical, the `beta = 1` catalogue
regenerating identically in **4.3 s**, pattern C identically across all 280 per-row records
in **1.6 s**, and pattern A, which the producing thread declined to claim because a combined
rerun exceeded its session timeout, regenerating identically across all three shards, 56
orbits all zero, in **about 32 s at six workers**.

A comparable measurement exists for the `(3,1) s=1 x=2` four-hole work: a fresh run from
source reproduced the frozen ledger exactly, every one of 24 branch aggregates, all 34 job
counts and all five stat sums, in **134 s wall, 376 s CPU at six workers, 313 MB peak, no
swap**, with the one-colour branch reproducing `104,832 / 8,952 / 3,818 / 0` in **0.54 s**.

## 7. `delta = 4`, the `(1,3)` column

This is the hardest family and the one that finished last. All nine `(1,3)` cells share one
exact outer database, so the expensive outer layer was built once.

### 7.1 The shared outer layer

**The mass-15 circulation census.** 110,126,456 raw unordered cycle multisets over the 17
partitions of 15 into parts of size at least 3, filtered to 1,640,928 syndrome-zero, then
1,328,208 distinct parity-admissible circulations, then 1,865 orbits under the twisted
symbol action, of which **1,860 are integrally realizable** by 27 distinct entered loops.
Five orbits are not realizable, of sizes 144, 144, 240, 720, 240.

**Cost: 11 s and about 475 MB**, regenerated from scratch here, giving a bit-identical
admissible file. The specification had forecast about 5.3 GB and a multi-hour job; the
implemented generator collapses the stream during generation instead of writing it.

**A defect you must know before regenerating.** `mass15_census_orbit_reps.bin` is **not
order-reproducible**: the same set comes back, but 1,864 of 1,865 positions differ between
runs, because the quotient iterates a hash set. The five non-realizable orbits are
identified by **index** in the shipped artifact, so those indices are meaningless after
regeneration; shipped index 36 lands at regenerated 699. **Use the canonical keys recorded
in `math/MATH.md` §8.31.6, never the indices.**

**The entered-loop cover database.** Every 27-loop realization of the 1,860 realizable
orbits: **6,408,453 normalized covers**, per-orbit min 4, median 2,423, mean 3,445.4, max
9,576, **153,921,960 bytes packed, 31 MB compressed**. Regeneration time: **not recorded**;
the verification of it reproduces `{"orbits": 1860, "covers": 6408453, "verified": true}`
by re-deriving each record's full 120-coordinate multiplicity vector rather than trusting
the enumeration path.

### 7.2 The `s = 5..9` cells, by the R0 to R2 pipeline

Each is an exact physical partition into R0/R1 conflicts and residuals, followed by an
uncapped R2 exhaustion. Zero four-port completions in every one.

| cell | partition | R2: kernels | unique masks | metric path covers | unique covers | fixed-start covers |
|---|---|---:|---:|---:|---:|---:|
| `(1,3) s=5` | 13,094 = 6,608 + 6,486 | 2,586 | 1,131 | 15,374 | 7,084 | 376 |
| `(1,3) s=6` | 8,590 = 3,488 + 5,102 | 4,100 | 1,496 | 59,560 | 24,103 | 488 |
| `(1,3) s=7` | 7,288 = 3,808 + 3,480 | 34,894 | 23,680 | 271,548 | 130,411 | 1,178 |
| `(1,3) s=8` | 9,910 = 3,280 + 6,630 | 84,930 | 25,027 | 1,920,610 | 623,471 | 3,796 |
| `(1,3) s=9` | 37,258 R1 survivors at `d_A = 0` | 30,009 trees | not recorded | 12,645,430 weighted | not recorded | 40,480 |

**Wall-clock: not recorded for any of them.** One process note that is recorded and matters
more: the first full `s = 9` verifier run **failed closed** at 28,411 structural keys
because a redundant clean-loop-mask coordinate split 1,190 cache classes. The corrected
key gives 27,221, and **no negative was accepted before the rerun passed.**

The `s = 10` and `s = 11` cells are cheaper: `s = 11` gives 69 layouts, 49,680 abstract port
configurations and 1,576 support-free residuals, all 1,576 killed by a mandatory class or
boundary-loop vertex with no kernel enumeration at all; `s = 10` gives 2,448 residuals to
zero in the full branch, and a one-hole branch of 5,508,000 clean-side triples,
5,300 boundary-feasible residuals, 1,279,816 complete rooted trees and 43,268 fixed-start
two-path covers, all to zero.

### 7.3 The four archived `(1,3)` cells

`s = 1`, `s = 2`, `s = 4` and `s = 3` are archive-backed. Their recorded work is in
`archives/INVENTORY.md`. In summary: `s = 1` is 968 kernels, 609,987 kernel/layouts, 84
chain specs, 112,922 raw templates, 63,782 external records; `s = 2` is 1,060 `T2` and
30,462 `U2` records; `s = 4` is 16 branches, layouts `[909, 438, 171, 45]`, `L5` catalogues
1,839,000 / 3,245,404 / 3,728,348 / 3,487,814 and five-loop kernels 76,625 / 1,670,256 /
16,861,783 / 104,683,172.

### 7.4 The final cell, `(1,3) s=3 j=1 x=0`

The only object in the campaign with a measured independent replay time.

```
705,944       anomalous physical-port records   (968 two-loop + 27,546 three-loop + 677,430 four-loop)
[1164, 585, 240, 75, 18]   exact three-region layout counts at Delta_A = 0..4
250,666,902   kernel/layout configurations
2,795         class/loop-disjoint side pairs
0             complete residuals, in every one of the 15 branches
```

Only the four-loop `d = 4` catalogue is new to this cell: **122,372 records, built through
379 memory-safe generation shards.** The other three input catalogues are the ones
`l3_s1`, `l3_s2` and `l3_s4` already published, so three previously hash-bound releases
corroborate the inputs of the final one.

**The archive was executed twice under different shardings**, 1,658 frozen shards against
1,419 independent replay jobs, with all 154 shards that reached a nonzero class-disjoint
side pair replayed exactly. An adversarial audit then ran **a fresh full replay of all
1,419 jobs in 319.83 seconds, with zero residuals**, validated all 705,944 records
semantically rather than by checksum, passed all 422 internal checksums on a fresh
extraction, and ran a separate clean-room engine that returned zero on the hardest sector,
four-loop `d = 4`.

**319.83 seconds is the single most useful number in this file.** The last and hardest cell
of the proof replays end to end in about five minutes, once you have the archive.

## 8. The corpora

These support no cell. They exist for calibration and for refutation, and one of them
refuted a theorem of ours.

- **The 872 census.** 22,062 symmetry-distinct classes in the local corpus, of which 21,550
  are saturated and **512 are not**; those 512 are exactly the 512 numerical failures of
  `kappa <= 4(e+1)`. This is what refuted `thm:872-saturated` (`ERRATA.md` §2). Generation
  cost: **not recorded.**
- **The length-874 stratum.** 42,288 distinct exact-simple length-874 words at
  `(e,l) = (1,6)`, verified on two machines, produced while testing **11,421,056,160
  relocations**, none of which reached length 872 or below. A large but local negative that
  proves nothing. Cost: **not recorded.**
- **The `n = 5` calibration set.** All eight minimal length-153 superpermutations, in
  `witnesses/n5_minimal_census.txt`. Free.

## 9. For scale, what exhaustive search costs instead

This is the reason the proof is a reduction and not a search.

- The Chaffin-method distributed effort recorded roughly **10^8 CPU-hours**; `w = 121`
  alone took **74 million CPU-hours and 4.4 x 10^15 search nodes**.
- That effort's own timing table gives a cost growth of 3.7 to 4.7 times per waste level.
  Extrapolated to `w = 146`, the level that would settle 871, it is **10^22 to 10^24
  CPU-hours**, about 10^18 CPU-years. GPU clients at four to five times faster buy half a
  level. That route is closed permanently, and so is SAT, for a structural reason: the core
  is a pigeonhole argument, and pigeonhole has exponential resolution lower bounds.
- Roughly 10^8 CPU-hours of exhaustive search have contributed **zero** to the state of the
  art on the lower bound.

Everything in sections 1 to 8 above is small by comparison, and that is the whole point.

---

## What is not recorded anywhere

Stated in one place so a reader does not have to infer it from the absences above.

- **Total campaign wall-clock or CPU-time. Not recorded.**
- **Hardware for the producing runs**, other than the handful of "six workers" and peak-RAM
  notes quoted above. **Not recorded.**
- **Per-cell time for any of the large `delta = 4` enumerations**, with the single
  exception of the 319.83 s final-cell replay. **Not recorded.**
- **An end-to-end regeneration on any machine.** Never executed (`GAPS.md` §8).

If you regenerate any of this and record a time, we would like to have it. Open an issue.
