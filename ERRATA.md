# Errata

Every claim made and withdrawn during this work, with what moved and what did not. A proof by
exhaustion fails in one characteristic direction — a silently narrowed universe — and that failure
is invisible to any checker which tests the conclusion rather than the scope. This record exists so
that a reader can judge our error profile from evidence instead of assurances.

## Withdrawn claims

| claim | actually | cost |
|---|---|---|
| `sum B_i <= Delta` (exposed gap budgets) | a component revisit manufactures five budget units; false. The corrected quantity is the fully intervalized budget `Gamma = Delta + 5q` | `a(6) >= 871` was retracted and re-proved by a different route — the most expensive error in the campaign |
| `thm:872-saturated` (every length-872 word is saturated) | 1,024 of 44,120 stored renderings refute it; the 512 symmetry-distinct non-saturated classes are exactly the failures of `kappa <= 4(e+1)`. The correct instrument is `kappa <= 5h + 4(eta+1)`, zero failures | no cell verdict; invalidated a classification programme. The checker had asserted the conclusion instead of testing it |
| `M(budget) < B` forces an improper transition | the split alone supplies the non-macro; refuted by a frozen, independently reproduced witness | a sector reduction withdrawn; both affected cells re-closed on enlarged envelopes, no verdict change |
| "the cell is signed" for `(3,1) s=2 j=3` | only its `beta = 1` branch is signed; the `beta = 0` branch has no archived source | one tier; a branch signature had been generalised to a cell |
| `(1,3) s=1` as an all-object kill | the invoked lemma's safe form is canonical-only; the canonical zero is signed | none downstream — `scope:canonical-suffices` already bridges, and the rung's scope was already canonical |
| `cellclass:d4-l3-highs` certificate | its "relaxation" enumerated only proper ports, omitting 1,840 tuples | verdict re-attributed, not repaired: all three cells are redundantly killed by two `V-2impl` theorems, and the dependency edge now points there |

## Corrected counters

| counter | published | actual |
|---|---|---|
| `s4` loader | `systems = 0`, `pairs = 0` | parses none of its 260 cases; corrected replay: 9,292,356 systems, 438,564 partial pairs, zero complete quads |
| `s5` orientations | 711,536,400 | true disjoint total 711,244,800 (retry shards double-counted) |
| `T2_d5` | 96 | 92 two-loop plus four one-loop `S2_d0` records |

Every affected zero survives: each search consumed a superset of the intended input.

## Corrections in the other direction

A ledger that understates evidence is also wrong, and two defects did:

- **Understated replay coverage.** An independent thread's 16 cell signatures were recorded but
  never joined to the cell-ownership map, leaving eight cell classes displayed below `V-orch` while
  every cell in them had been independently replayed. The join is now code
  (`src/verify_replay_signature_map.py`) and fails on understatement or over-promotion alike.
- **A workflow described as a dependency.** Eight rows depended on a four-level description of the
  refinement pipeline — documentation, not a theorem — whose `L` tier propagated into the headline.
  The implication actually used is elementary and is now proved (`thm:refinement-zero-soundness`);
  the edge is removed. The dependency graph must point at the implication used, not at an umbrella
  description.

## Prose imprecisions

- The `beta` filter was written in places as `beta <= min(j, s-1)`, which at `s = 0` reads
  `beta <= -1`. The implementation always carried a `max(s-1, 0)` guard; the correct statement
  (`beta = 0` at `s = 0`) is now in `CLAIM.md`. No verdict affected.
- `|L_A| <= 3` in the `s = 3` reduction prose; the correct bound is four, and the archive covers it.
- "209 `delta = 4` cells": 209 is the whole universe across `delta = 1..4`; the `delta = 4` level
  is 115.
- `confinement_cells(delta)` defaults to `drop_l0=True`; the `delta = 5` census quoted from it
  (`190 -> 15 -> 5`) describes the narrowed universe, the full one runs `196 -> 21 -> 6 -> 5`.

## Producer-thread defects, self-caught

A fast helper whose `HKKH` branch was a no-op (every receipt from it retracted); a clean-chain
catalogue short by 13 categories (all provisional zeros discarded, universe rebuilt from first
principles); an overwritten shard log (the missing interval identified exactly and replayed); an
under-generating deficiency prune (the run discarded rather than patched); a parser that spliced
same-component blocks across weight-3 junctions (dependent releases carry their own block logic and
replay clean); a narrowing default (above). Six instances of one shape — the universe got smaller
and nothing said so — all caught, five by the thread that introduced them.

## Findings of the first external adversarial review (Raudvere, 2026-07-29)

Within a day of release, Uku Raudvere ran an independent adversarial review of the published
package (at commit `f386a8a`) and reported eleven findings, F-01 through F-11. All eleven were
verified against the repository and confirmed; none refutes the headline claim (the review
found no length-871 word, no filter violation, and no surviving cell object). The repairs
landed together in one commit. In summary:

- **F-01 (specification, the real catch).** Definition 5.3 defined a block's break state as its
  physical exit; Definition 5.5 requires the physical exit to be `T_g(z) = P^g(z)`. For gap
  `g > 0` these contradict, and the bundled nonsaturated 872 witness contains a component
  (entry `412356`, physical exit `623541`) that the old convention misclassifies. The corrected
  dictionary — virtual break state `z = S^g(physical exit)` — existed in MATH §8.19.1 but had
  not been propagated to the paper, glossary, or legacy instrumentation. All are now on the
  virtual convention; `one_face()`/`transfers()` were rewritten and record both states. No
  computed cell verdict moved (`src/port_macros.py` was already correct).
- **F-02 (test scope).** Two tests claiming to run on "every witness" drew from a loader that
  omitted the nonsaturated 872 — the one object distinguishing the obsolete raw reset bound
  `kappa <= (n-2)(1+eta)` from the correct generalized form. The witness is now loaded
  everywhere, and the tests assert the generalized bound and the virtual-state transfer
  convention (passing on all twelve witnesses, including the one that refutes the old claims).
- **F-03/F-04/F-05/F-06 (false paper claims, each with a local repair).** "Every known minimum
  is saturated" (refuted by the bundled nonsaturated 872); "exactly one deficient loop"
  (refuted by every full component of Houston's word; ledger wording adopted); "F1/F2 tight on
  everything that exists" (both filters have strict slack on the nonsaturated 872; sharpness
  reworded); `|A_g(z)| = 5 - g` without a domain (false at `g >= 6`; domain now explicit).
- **F-07/F-08/F-11 (stale or overstated status).** "Exactly" weakened to "sufficient to
  ensure" for the S1-S3 schema; the O6 obligation restated in its correct global form ("no
  live raw prefix may lose every carrier") with O4-O6 status imported from `GAPS.md`,
  including the six failed-then-rescued prune sites; Appendix C's block-packet evidence
  paragraph updated to the ledger's replayed state.
- **F-09/F-10 (ledger).** One row's human-readable statement contradicted its own
  machine-readable scope (fixed, with a validator guard so the class of defect cannot recur);
  `ledger.py validate` gained basic semantic hardening (closes_delta domain, receipt paths
  must be regular files or declared directories, count consistency) and an explicit
  trusted-input statement: the ledger JSON and checker sources are trusted inputs bound by
  git hash — validation is structural, and semantic binding is the audit artifacts' job.

The common shape, as the review itself observed, was synchronization: the paper, tests, and
ledger did not consistently state the same theorem, while the corrected forms already existed
in the repository. The review's disposition list is adopted as-is; the two highest-value open
directions it names (source-level forward-simulation audit of the fourteen packed consumer
scopes; lost-carrier audit of the seven insufficient prune certificates) are exactly the O5/O6
closure work already on the roadmap.
