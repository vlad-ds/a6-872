# Known gaps

**Every gap we know about is here**, each with its blast radius and its closure path. Nothing below
is a known error in the mathematics: every item is either an open obligation, an evidence shortfall,
or a defect in an artifact whose verdict survives on other grounds. If you find a gap not listed
here, that is a defect in this file as much as in the proof — please open an issue.

---

## 1. The effective tier, and what holds it

A result's tier is the weakest link over its whole dependency closure, computed by `ledger.py` and
displayed per cell class in `AUDIT.md` (own tier and effective tier both). For `a(6) = 872` the
effective tier is **`L`**: receipts from a single producing thread, with our own re-derivation of
every scalar, but without an independent replay of every enumeration.

**Twenty-two of the 115 `delta = 4` cells stand at effective `L`, in twenty classes.** Exactly
two cells carry that tier in their own right — the `s = 3` and `s = 4` members of the
`(2,2) j = 2 x = 0` column, enumerated by one implementation and never independently replayed.
Every other class at `L` is pulled down by one of the two explicitly open obligations of §2:
continuation abstraction (O5) and production prune certificates (O6), both wired fail-closed
into the ledger so the tier arithmetic cannot forget them. During the certification programme,
the `s = 5` and `s = 6` members of the same column were **reopened** for omitted case universes
and then re-closed at a strictly higher standard (§5); they now carry two-implementation
full-universe replays at own tier `V-orch`, as do `s = 7` and `s = 8` via the prune-evidence
bundle. Closing O5 and O6 moves eighteen classes at once, which is why they are the top-ranked
remaining work.

The remaining 93 cells stand at `receipts` or above. The `delta = 1..3` levels stand at `V-orch`
or better throughout.

## 2. The three conformance obligations

A zero from a search engine proves a cell empty only if the engine satisfies initialization
completeness, forward simulation, and acceptance completeness (paper §8, Theorem 8.1).
Under-generation is fatal and silent; these three obligations are exactly where it could hide.

**O4 — kernel-generator conformance: discharged for the production path.** The kernel-generation
theorem (`thm:general-kernel`) is proved, and at two loops an independent brute force agrees with
the generator on 437,760 kernels with symmetric difference zero. Whether the *production*
generator honours the theorem turned on two conditions: cyclic generation must permit
single-incidence additions (`r = 1`), and the deduplication key must carry every field a
transition reads. Both are now certified by an independent receipt
(`audits/kernel_generator_conformance_20260728/`): a from-scratch enumerator, importing nothing
from production, agrees with the frozen production generator with **symmetric difference zero
across all 423 `(beta, delta)` strata over 10,219,660 work assignments** at three and four loops —
the regimes where the two-loop census is provably blind — and a deliberately broken `r >= 2`
negative control misses 3,456 kernels, demonstrating the oracle detects exactly the feared
under-generation. The source conditions are hash-bound in the row note. The row is promoted to
`V-orch` and the four dependent `(1,3)` cells stand at effective `V-orch`. The certification is
scoped: it covers the named frozen generator and its l3 residual consumer path, and promotes
nothing else.

**O5 — continuation abstraction: open, and now the tier-holder.** The deep-search catalogues
compress raw states, and the obligation is forward simulation: the packed record may over-generate
but must not omit any continuation of any raw member. **This is the one open item that is a
logical obligation rather than an evidence shortfall**: if the compression lost continuations
anywhere, the affected zeros are unproven. It is a live concern, not a formality — the compression
is demonstrably lossy in continuation-relevant fields (14,464 collided packed fibres, 2,110 of
them with different trailing phase histories), and this failure class occurred twice in production
(§5). The obligation is a ledger row (`gap:continuation-abstraction`, tier `L`, no checker because
no forward-simulation receipt exists yet), wired fail-closed to the fifteen cell classes whose
kills consume packed-catalogue records — including, conservatively, classes whose exclusion could
not be proved — and it is what holds fourteen of them at effective `L`. The closure path is a
scoped containment check per interface family, seeded from the 2,110 differing-phase fibres: for
every collided fibre, either the consumer provably reads only packed fields, or the fibre is
re-expanded and all raw members shown to continue identically. The first tranche of those tests
has run: the tested consumer families (including the `mode_ok` family, probed with legal
zero-gap suffixes across the 2,110 differing-phase fibres) produced no consumer-visible
acceptance split (`audits/continuation_phase_fibres_20260728/`). That is evidence for the
tested families only; the fourteen consumer scopes listed in that audit's README remain
unexamined and are the next scheduled computation.

**O6 — prune monotonicity.** Every implementation prune needs its own soundness proof, and this
is deliberately not absorbed into the completeness theorem. The correct obligation is now stated
precisely — **no live raw prefix may lose every carrier** — which is strictly wider than the
older "every dropped record has empty continuation" wording (ordinary safe deduplication drops
records with non-empty continuations; the production kernel generator's frozen-state dedup is a
concrete instance). A schema theorem with four program-point obligations (initialization,
expansion closure, prune preservation, acceptance) and three per-site proof categories
(subsumption, invariant, resource bound) is in the record; a first submitted version of its
composition step was found unsound under adversarial audit and replaced. The certification programme has run: 208
certificate documents over every inventoried production prune site — 190 certified under the
corrected schema, seven insufficient, and six failed, each failure resolved by an independent
rescue or by the reopen-and-repair cycle of §5. The obligation row remains open until the
insufficient sites complete and the site-to-cell inventory replaces the conservative direct
edge; the per-site verdicts are ledger rows with hash-bound receipts.

## 3. The port theorem: finite premise closed, general form open

The port theorem's name covers two different claims, and separating them is what resolves a status
this project long recorded as contested.

**Closed (finite premise).** `Q(z) = z1 z2 z4 z5 z6 z3` has order 4 with 180 orbits, all of size 4;
each oriented triple lies in exactly 6 marked loops with the same-marker mate the unique
class-disjoint one; and over all 518,400 ordered cut-state pairs, the 720 exact-weight-3
good-to-good pairs with class-disjoint boundary-loop incidence all have target exactly `Q(source)`
— zero exceptions, established for arbitrary multi-loop reset-good components. These are the facts
the shipped derivations of filters F1 and F2 consume.

**Open (G1).** The general chain relation for **multi-loop full components** is proved only for
single-loop stars. Houston's witness contains a 25-loop full component, so the case is real. The
one piece of direct evidence is that on Houston the transfer is the identity across all three
component transitions, including out of the 25-loop component — one witness, not a proof.

**Resolution (28 July 2026).** The question is settled in the favourable direction, by
re-derivation plus adversarial audit rather than by assertion. An independent thread re-derived
`lemma:pro-reset` and `lemma:block-packet` from the enumerated finite premises alone; a second
independent thread audited that derivation adversarially, found four proof and scope gaps in the
submitted text, repaired each inside the same premise inventory plus one elementary lemma (the
`sigma = phi^2` dart-to-incidence bridge for ribbon trees), and confirmed the verdict: **F1, BP,
and all eight F1-only cells — `(2,1,4,2)`, `(2,1,5,2)`, `(3,1,5,1..3)`, `(2,2,10,1)`,
`(2,2,10,2)`, `(1,3,15,1)` — consume no G1, over every beta branch.** The boundary-local port
fact was confirmed by two independent implementations (the 518,400-pair sweep and a from-scratch
720-state construction, both with expected-output binding). The run-cap theorem holds in the
restricted scope actually consumed — chronological runs of distinct one-block, skip-free, full
components in canonical scope — and is deliberately not stated for arbitrary full components,
where it is unproved and its natural linearized strengthening is refuted by a frozen witness. G1
itself remains open at tier `sketch`, outside the closure, as a freestanding structural
conjecture. The six F1-killed `l = 0` cells were never exposed: they carry a separate
789,180,586-node exhaustion, and at `l = 0` every component is a single-loop star, where the
chain relation is proved.

## 4. Cells with unsigned evidence

**`(2,2) s = 3 j = 2` — closed, unsigned on provenance.** The original producer's 211 shards no
longer exist and the release omitted its shard manifest, so the frozen 547,754-row database's merge
is unreplayable; a full regeneration produces a genuinely different row set (symmetric difference
114,258, partly explained by the S3 defect of §5 and partly by the producer's unrecoverable
heterogeneous sharding). The cell's verdict rests on fresh computation instead: a complete recut of
606,950 precise-source states, with the 3,280 unexplained frozen rows retained fail-closed, gives a
610,230-state proof database with **zero completions**; an adversarial audit independently reran
all six archived zero branches from non-empty ranges and reproduced zero. What no computation can
restore is the original merge's provenance, and the cell is recorded accordingly.

**`(3,1) s = 2 j = 3` — fully signed, at last.** The `beta = 1` branch is signed by a fresh
source replay: 140,480 completion identities, all 17,560 groups proved beta-homogeneous, 13,424
`beta = 1` identities all UNSAT under two agreeing closure engines. The `beta = 0`, `h = 3`,
`J_good = 1` branch — for most of this project's life a claimed sweep of 182,460 overlays with no
archived source — has been recomputed from the declarative definition by two independently
written implementations (different search decompositions, literal agreement on all 182,460
branch identities, zero terminal survivors) and is archived with receipts. The historical
provenance gap is recorded; the verdict stands at `V-2impl`.

## 5. Two release archives are defective; their replacements pass

Two of the 21 archives in the deposit do not establish what they claim, and a reader must not take
their shipped results at face value. In both cases a fresh replacement computation establishes the
verdict, and the replacements have shipped (`ship/sol_recut_20260728/`, hash-verified, shard
manifest included); the retired archives are preserved for the record.

| archive | defect | what survives |
|---|---|---|
| S4 (`s4_j2_x0_release`) | the producer compacted away empty positions while the consumer read four IDs; its shipped `systems = 0, pairs = 0` is invalid | a corrected positional replay: 260 cases, an exact eight-range cover of `[0,720)`, 134,222,920 configurations, 9,292,356 port systems, 438,564 partial pairs, **0 complete quads** |
| S3 (`s3_j2_x0_complete_release`) | the emitter skipped 1,290 empty `HKKH` layouts; 5,614 reachable states are absent from the frozen database | an empty-aware exact forest over the missing layouts finds **zero completions** |

The pattern in both is the same — the archived implementation fails, a replacement computation
passes — and the distinction must not be blurred in either direction. Cite the replacements.

The same pattern recurred twice more, caught by the prune-certification programme **before**
announcement: the frozen `S5` and `S6` full/full scans of the `(2,2) j = 2` column omitted
empty-outer-region case families (896 rows / 645,120 configurations and 352 rows / 253,440
pairs — at `S6`, 380 genuine scan survivors the frozen pipeline had never examined). Both cells
were **reopened in the ledger**, the complete universes were regenerated from the declarative
definitions and swept by two independent implementations (exact semantic survivor-set equality,
zero completions), and the cells were re-closed at own tier `V-orch` — a strictly higher
standard than before the reopening. The defect rows and the full reopen-repair history are
retained.

## 6. Published counters that are wrong

Three, found by replay and adversarial audit. Every affected zero survives, because each search
consumed a superset of the intended input. They are published rather than silently corrected so
that a reader who finds the discrepancy can tell that we knew.

| counter | published | actual |
|---|---|---|
| `s4` loader | `systems = 0`, `pairs = 0` | the loader parses none of its 260 cases; corrected replay: 9,292,356 systems, 438,564 partial pairs, zero complete quads |
| `s5` orientations | 711,536,400 | double-counts retry shards; true disjoint total 711,244,800 |
| `T2_d5` | 96 | 92 two-loop records plus four one-loop `S2_d0` records |

## 7. Known limits of the validator

`ledger.py validate` cannot detect two semantically destructive mutations: redistributing cell
counts between rows (caught at `delta = 4` only, by the ownership map, and nowhere else), and
retagging every canonical-only kill as all-object (not structurally detectable; it rests on per-row
`dead_for` evidence). Both holes are asserted as open by `verify_redteam_r2.py`, so neither can be
quietly forgotten; closing them is tooling work on the roadmap.

## 8. What has not been done

- No independent replay of the `(2,2) j = 2` column's enumeration (six cells).
- No formal (Lean/Coq) verification of any part.
- No clean-room reimplementation of the enumeration engines. The coordinate system and the
  209-cell partition themselves **have** been recomputed clean-room (2026-07-28): an isolated
  implementer, working from the published definitions alone with no access to source, expected
  values, or literature, reproduced every coordinate of Houston's 872, a non-saturated 872, and
  all eight n = 5 minima exactly, all eight structural identities passing edge-by-edge, and the
  209-cell enumeration with the correct per-level counts. The frame is independently confirmed;
  the engines that search inside it are not.
- No end-to-end regeneration on hardware other than the authors'.

## 9. Why the open obligations are stated as open

Six times during this work, an enumeration's universe silently narrowed — a catalogue short by
thirteen categories, a relaxation that enumerated only proper ports, an under-generating prune, a
splicing parser, a helper branch that was a no-op, a narrowing default. All six were caught, five
by the thread that introduced them, and every one is recorded in `ERRATA.md`. For a proof by
exhaustion this is the only failure direction that matters, and it is invisible to any checker that
tests the conclusion instead of the scope. That detection record is why the obligations above are
stated as open obligations with closure paths, rather than assumed satisfied: the process
demonstrably catches this class of error, and demonstrably cannot certify that no instance remains.
