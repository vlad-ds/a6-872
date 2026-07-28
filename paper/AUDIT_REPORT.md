# Audit and provenance report for the proof that `a(6) = 872`

Companion to `a6_872.md`. That document carries the mathematics. This one carries everything that
makes the result an artifact rather than an argument: how it was produced, what went wrong and was
withdrawn, what adversaries found, what the evidence tiers mean, and where the certificate is
thinner than the proof.

It is written for two readers. The first is a referee deciding how much to trust the computations.
The second is anyone who intends to run a similar machine-assisted campaign, because the most
transferable output of this project is not `a(6) = 872` but an account of how a proof by exhaustion
actually fails and how to catch it. Section 4 is the centrepiece; everything else is context for it.

---

## Contents

1. The AI process, disclosed
2. The campaign chronology
3. Withdrawn claims and corrections
4. **The failure schema: projection before composition**
5. The compiler analogy, and the type that was missing
6. The adversarial record
7. The evidence machinery
8. Defects in releases and tooling that carry no verdict
9. What would raise the tier

Two conventions from the proof paper carry over. The **vocabulary** (closed / enumerated-zero /
certified / replayed / independently regenerated / unsigned / open) is §1.2 there and is used with
no synonyms. The **unsound direction**: for a proof by exhaustion, exactly one kind of mistake is
fatal and silent — the enumerated universe getting smaller than the intended one. Over-generation
costs time and produces candidates that get investigated. Under-generation produces a zero that was
never earned, and no checker that tests the conclusion rather than the scope can see it. Every
failure recorded below is an instance or a near miss.

---

## 1. The AI process, disclosed

The mathematics, the search, and the proof engineering were carried out by AI systems under human
direction. The human author set strategy, allocated work between independent AI threads,
adjudicated disagreements, and decided what was claimed; the human author did not derive the
theorems by hand and did not personally check the enumerations.

The work ran across concurrent threads with distinct roles: an **orchestrator** holding the shared
documents, ledger and checkers, re-deriving every scalar before accepting a claim; **consultation
threads** supplying structural theorems and the large cell closures (three separately reasoned
instances, not one thread); **solver threads** building and running the enumeration engines;
**replay threads** re-running previously closed work from source and reporting what did not
reproduce; **red teams** attacking finished artifacts with a mandate to break them; and
**specialist threads** taking single questions to a verdict.

Four standing rules did most of the work. Each was written in response to a specific failure, and
the failures are in `ERRATA.md`.

- **Claims live in the ledger.** A claim is a row in `ledger/` or it does not exist; status words
  in prose are generated, never typed. The validator refuses any row at tier `receipts` or above
  with no checker and no receipts path.
- **Every task prompt declares its universe**: closure (metric or canonical), object class, gap
  range, revisit policy, parse convention. The metric and canonical closures provably differ
  (4,278 records against 4,193 at local surplus 2), so an engine that does not say which it
  implements cannot be accepted. This rule exists because a brief asserting `beta = 0` was once
  sent to two independent engines, which then agreed *inside* an assumption supplied to both — a
  monoculture hole created by the orchestrator and recorded on the affected rows.
- **Calibration contracts are counts, not verdicts**, and two implementations count as independent
  only when their node counts differ. A verdict-only calibration once let an enumerator
  under-count 255 against 300 and still look correct; two "independent" engines once agreed at
  3,490 nodes, which is code-level, not tree-level, independence, and the ledger says so.
- **Shared documents have one writer, and every mathematical claim also lives in code or a test.**
  A concurrent-write incident silently clobbered two sections of the derivation record; they were
  recoverable only because the corresponding code files were untouched. Prose is not a backup.

What the AI provenance changes about how to read this: two things, in opposite directions. The
volume of independent cross-checking is unusually high — twenty previously closed cells were
re-run by a thread that had not produced them, which declined to sign four; adversarial threads
attacked the finished result under instructions that a tier-lowering finding outranks a
confirmation. It also makes *fluent wrongness* cheap: twice a checker passed while the statement
it reported was false, once because an unlicensed inference lived in the checker's message text
rather than its condition, and once because a checker asserted its own conclusion instead of
testing it. A green checker is evidence about the condition it tests and about nothing else it
prints. The detection record defines the threat model: it demonstrates that several classes of
silent narrowing are detectable by this process, and it is not a certificate that none remains.

Journals differ in what AI assistance they permit; this section and the proof paper's §1.3 are the
disclosure, and we will conform them to any venue's stated policy on request.

## 2. The campaign chronology

The campaign ran 25–28 July 2026. Each rung is the statement that a whole `delta` level of the
confinement partition is empty.

| date | event |
|---|---|
| 25 July | independent replication of the published `W(6, ·)` table; defect algebra and split tax proved; the `l = 0` column killed by exhaustion (789,180,586 nodes) |
| 25 July | **`a(6) >= 869`** on two implementations; the saturation theorem (867 is the exact ceiling of the edge-additive frame); the confinement theorem reduces the problem to 209 finite cells; filters F1 and F2 |
| 25–26 July | **`a(6) >= 870`** via the clean-component reduction |
| 26 July | **`a(6) >= 871`**, all 60 `delta = 3` cells dead — claimed once before and **retracted** in between (`ERRATA.md` §1), then re-proved by a different route |
| 27 July | replay debt worked down; the priced columns get in-package checkers; `beta <= s - 1`, the oldest uncited load-bearing assumption, found and proved |
| 28 July | **`a(6) = 872`**: the last cell closes on the full corrected 15-branch envelope; the round-2 adversarial audit signs the final cell and corrects four claims; a second independent review round; the clean-room frame test passes |

The open-cell frontier ran `130 -> 91 -> 50 -> 43 -> 38 -> 36 -> 32 -> 31 -> 29 -> 28 -> 24 -> 21
-> 20 -> 17 -> 14 -> 9 -> 2 -> 1 -> 0` across checkpoints. Two features of this history matter.
The retraction sits in the middle, not at the start: a campaign log with no retraction in it is
either lucky or not looking. And the most valuable outputs were often negatives — the saturation
theorem forced the change of frame; the six-skeleton result showed coverage arguments could not
finish; the no-phase-transport finding killed a planned filter; the `M(g) < B` refutation saved a
wrong closure. In each case a thread asked to confirm something reported it false.

## 3. Withdrawn claims and corrections

`ERRATA.md` is the complete record — every withdrawn claim, wrong counter, and prose imprecision,
with what moved and what did not. It is deliberately not duplicated here. What this report adds is
the classification: each erratum is an instance of the single failure schema of Section 4, and the
instance table there maps them. Two summary facts a referee should carry: **no erratum moved a
cell verdict** — every affected zero survived, in each case because the search consumed a superset
of the intended input or because a redundant kill existed — and **the discovery rate had not
converged to zero when the campaign ended**; the final day produced two defective archives
(`GAPS.md` §5).

## 4. The failure schema: projection before composition

### 4.1 The symptom and the mechanism

The campaign's failures share one summary: a silently narrowed universe. Six times, in every kind
of thread including the orchestrator's: a catalogue short by 13 categories; a relaxation
enumerating only proper ports; a prune that under-generated; a parser splicing blocks across
junctions; a helper branch that was a no-op; a default hiding six cells. That is the symptom. The
mechanism is the same in every case:

> **A quotient, normalization, relaxation or compression was composed with a later step without a
> proof that it preserved the relevant future behaviour.**

Call the quotient `alpha`. Every failure is one invalid inference:

```
P holds of alpha(u)   =/=>   P' holds of every u' in the fiber alpha^{-1}(alpha(u))
```

**Projection before composition**: a property established about a summary is used as if it were a
property of every object the summary represents. The summary is usually correct. The lift is the
error.

### 4.2 The named theorem schema

**Theorem schema (continuation soundness).** Let `U` be a concrete universe of partial objects,
`alpha : U -> A` an abstraction, `Cont(u)` the completions of `u` inside `U`, and `Cont#(a)` the
abstract completions the downstream procedure explores from `a`. A zero produced downstream proves
`U` empty **provided** `Cont(u)` is carried into `Cont#(alpha(u))` for every `u`.

Three consequences make the schema usable. Exact congruence is optional — only one direction of
inclusion is required. Over-generation is acceptable — it costs time, never soundness. And missing
one concrete continuation is unacceptable *and invisible*: there is no observable difference
between an engine that explored a complete universe and found nothing and one that explored a
narrowed universe and found nothing. Both print zero.

The practical rule that follows: **failure to prove a symmetry should increase the state space,
never remove branches.** A symmetry you can prove is a legitimate quotient. A symmetry you believe
is an optional compression, and if you cannot prove it, you keep the state.

### 4.3 The instances

Eight instances: five realized failures, three risks an audit had to rule out.

| # | instance | the fiber that was ignored | status |
|---:|---|---|---|
| 1 | `Delta` used as residual budget without retaining `q` | components split into blocks; each split manufactures 5 units | **realized**; retracted a rung; fixed by `Gamma = Delta + 5q` |
| 2 | independent per-component normalization before the global join | routes whose component supports interact | **audited, passed** — the engines build one joint route state |
| 3 | a `Q`-quotient erasing relative phase before a portfolio join | portfolios differing only by relative phase | **narrowed** — no independent normalization found |
| 4 | compressed catalogue states merging objects with different futures | raw states with equal keys, different continuations | **open** — obligation (O5) |
| 5 | "`M(g) < B` forces an improper transition" | the split of a skip-free tree supplies the non-macro | **realized**; refuted by a frozen witness |
| 6 | a canonical-closure result generalized to all objects | non-canonical metric objects | **realized**; scope withdrawn |
| 7 | a signed branch generalized to a cell | the other branch of the same cell | **realized**; tier corrected |
| 8 | a documentation row treated as a theorem dependency | the narrower implication actually used | **realized**; edge removed, implication proved |

Note the range: instances 1, 3, 4, 5 are mathematical quotients; 2 is architectural; 6 and 7 are
quotients over *scope*; 8 over *provenance*. The schema does not care which layer the projection
lives in, and that is the point. The symptom framing ("do not narrow the universe") is advice
nobody can follow; the schema is actionable — enumerate every place the pipeline replaces an
object by a summary, and for each produce the continuation inclusion as a statement with a proof
or a finite check. That list is finite, and the obligations (O1)–(O8) of the proof paper's
Section 8 are what comes out of walking it.

## 5. The compiler analogy, and the type that was missing

The proof is a chain of representations, each a lowering of the last: word → covering simple path
→ arcs and the incidence graph → components and blocks → catalogue states → a zero certificate.
Every arrow is a compiler pass, and every pass must preserve semantics in the safe direction —
the inclusion of §4.2. A compiler that optimizes away a reachable branch produces a wrong program;
a proof pass that quotients away a reachable continuation produces a wrong zero. They are the same
bug, they cluster at the same place (pass boundaries, where one pass's invariant is assumed rather
than carried), and they are hard to see for the same reason: each pass, considered alone, is
correct.

Most observed errors would have been **scope-type errors** under a discipline carrying six
components with every claim:

| component | records | prevents |
|---|---|---|
| concrete domain | words / walks / simple paths / canonical | instances 6, 7 |
| parameter slice | which coordinates and fiber values are fixed | the `beta` monoculture; 7 |
| symmetry quotient | which group, which representative rule | 3; the 90-to-45 count |
| approximation polarity | over- or under-approximation | 1, 4, 5 |
| boundary signature | interface state at seams: ports, phases, masks, chronology | 2, 4 |
| provenance | theorem / computation / description | 8 |

The ledger carries two of the six as machine-checked fields (`scope` and `tier`), and those are
exactly where drift was caught. The other four live in prose. The transferable recommendation:
make all six machine-readable, and let the validator refuse a composition whose scope types do not
compose.

## 6. The adversarial record

### 6.1 Round 1

The first red team's principal outputs were two confirmed defects in our own tooling — the
`components.Path` block-splicing parser and an invalid kernel-join certificate script (both in
Section 8, neither carrying a verdict) — and the discovery that one cell class's certificate was
unsound (the proper-only "relaxation"; verdict re-attributed to two redundant theorems,
`ERRATA.md`).

### 6.2 Round 2

The second red team attacked the finished result, with the final cell's release archive as its
principal target. The archive survived: 422 checksums; semantic validation of 705,944 records;
independent catalogue counts in every sector; 154 load-bearing shards replayed with zero
residuals; a fresh full replay of 1,419 jobs; a separate clean-room engine on the hardest sector,
zero. It hunted specifically for this campaign's own failure modes — a hidden proper-only
restriction, a forced non-empty region, a missing forest shape, an invalid seam, an unsafe
normalization — and found none.

Its verdict was precisely mixed, and the mix is the credibility: it **signed** the final cell's
envelope, zero, and (conditionally) the whole cell and the canonical-suffices bridge; it
**rejected** the kernel-join script and `ledger validate` as evidence for the bridge; it found the
`T2_d5` counter false (and the zero safe); and it declined to sign `a(6) = 872` as a referee-grade
global certificate. It corrected four of our claims — all accepted, no verdict moved — and showed
the ledger validator accepted four semantically destructive mutations; two are now rejected and
two are recorded as open (`GAPS.md` §7), with the reproducer asserting the inverted per-mutation
truth so that neither hole can be quietly forgotten.

### 6.3 The five named risks

The same audit ranked five ways the multi-component enumerations could have narrowed their
universe; full statements in `GAPS.md`. **A** (portfolio convolution): passed — the engines build
one joint route state and require all 120 classes at completion. **B** (deficiency additivity):
resolved — components partition the loops and incidences, so `sum_H d_H = Delta` exactly. **C**
(`Q`-orbit quotienting): narrowed — no independent normalization found. **D** (continuation
abstraction): open — obligation (O5). **E** (cut count tightness): proved. One number from A is
worth restating because it has exactly the shape of the defect we hunt: the production code uses
45 chronological patterns where the raw labelled count is 90. Halving a universe is normally the
signature of under-generation; here it is an exact free-orbit quotient with zero fixed words, and
it was checked orbit by orbit rather than accepted as an argument.

### 6.4 The second independent review (28 July 2026)

A separate review round examined the assembled package across eight surfaces, with each serious
finding re-verified adversarially. Its confirmed findings, all accepted and remediated in this
revision:

- **The port-theorem question's blast radius quantified.** Eight cells at `delta = 3, 4` have
  filter F1 as their only recorded closure, beyond the four packet cells previously disclosed.
  This sharpened §9.4's contested status from a labelling question into a countable one, and drove
  the name-split resolution of Section 7.3 below.
- **Obligation (O5) had no ledger row**, so the weakest-link machinery could not propagate it and
  the effective-tier headline understated its surface. The row (`gap:continuation-abstraction`,
  tier `L`) is now wired fail-closed to the fifteen cell classes whose kills consume
  packed-catalogue records, and the headline moved from ten to twenty-two cells at effective `L` —
  the honest direction.
- **The audit matrix displayed own tier rather than effective tier per cell class**, overstating
  22 class rows (33 cells). The generator now emits both tiers, counts the headline by effective
  tier, and regenerates deterministically (verified byte-identical across runs).
- **An entry document asserted a resolution the ledger did not contain** ("the mathematics is
  complete") — replaced everywhere by the paper's conditional formulation.
- **The production kernel generator was source-audited** against obligation (O4)'s two conditions,
  and both hold in the shipped source (`r >= 1` additions unconditional; the deduplication key is
  the full frozen state). The probe was then hardened into an independent receipt
  (`audits/kernel_generator_conformance_20260728/`): a from-scratch enumerator agreeing with the
  frozen production generator with symmetric difference zero across all 423 `(beta, delta)`
  strata over 10,219,660 work assignments at three and four loops, with a deliberately broken
  `r >= 2` negative control missing 3,456 kernels — proof the oracle detects the feared
  under-generation — and byte-identical receipts across two interpreters. The row is promoted to
  `V-orch` and the four dependent `(1,3)` cells stand at effective `V-orch`.
- **A wrong figure**: one derivation-record section called Houston's largest component 21 loops
  where three others say 25. Computed from the witness, the component profile is `[25, 2, 1, 1]`;
  corrected.

The same round re-derived the arithmetic backbone and the 209-cell partition independently with
zero discrepancies, re-established the upper bound clean-room, and confirmed the priority record
externally.

### 6.5 The clean-room frame test (28 July 2026)

Everything else in this report verifies work inside a frame the campaign built. One check tests
the frame itself: an isolated implementer, given only the published definitions with every worked
example and expected value removed, and the witness words under neutral filenames, recomputed the
entire coordinate system and cell enumeration from scratch. The result was exact agreement:
every coordinate of Houston's 872 (`v=29, l=5, s=25, e=0, Delta=0, B=4, x=0, j=0, kappa=4,
beta=0`), of the non-saturated 872 (`s=23, Delta=2, kappa=6`), and of all eight minimal `n = 5`
words; all eight structural identities passing edge-by-edge on all ten words; and the 209-cell
enumeration with per-level counts 8/26/60/115. The implementer reported that no ambiguity in the
definitions changed a numeric result. This is the strongest single piece of evidence that the
reduction's definitions pin down the objects they claim to, and it closed the highest-value item
on the campaign's own task register.

### 6.6 The certification programme and the reopen-repair cycle (28 July 2026)

A per-site certification of every production prune under the corrected schema (208 certificate
documents: 190 certified, seven insufficient, six failed) produced the project's most serious
late findings: the frozen S5 and S6 full/full scans of the `(2,2) j = 2` column had omitted
empty-outer-region case families — at S6, 380 genuine scan survivors the frozen pipeline had
never examined. Both cells were **reopened in the ledger**, which displayed `Open cells: 2` and
a weakened rung while the repair ran: complete universes regenerated from the declarative
definitions, swept by two independent implementations with exact semantic survivor-set equality
and **zero completions**, then re-closed at own tier `V-orch` — a strictly higher standard than
before the reopening. The same programme proved the L1/S3 packet-key digest substitution exact
(39,300 buckets, literal within-bucket equality, zero conflicts), and replaced the project's
oldest unarchived claim — the 182,460-overlay sweep — with a double-implemented, archived
computation at `V-2impl`. The reopen-repair archaeology is retained in full: the ledger's
history shows the honest sequence closed, reopened, repaired, re-closed.

## 7. The evidence machinery

### 7.1 The ladder

| tier | meaning |
|---|---|
| `V-2impl` | two implementations that do not share code agree |
| `V-orch` | re-derived or replayed by us, or independently replayed by an outside party |
| `receipts` | a hash-bound archive whose own verifier passes here |
| `L` | receipts from one thread, our own scalar re-derivation, enumeration not replayed |
| `agent` | another thread's word, no artifact on disk here |
| `sketch` | an argument, not yet an artifact |

A result's tier is the **weakest link over its whole dependency closure**, computed rather than
asserted. That rule is the single most useful piece of machinery in the project: it makes the
honest number cheap to obtain and expensive to fake. One ordering defect is on record: the ladder
originally ranked `agent` above `L`, which the definitions do not justify. The order is corrected
to `sketch < agent < L < receipts < V-orch < V-2impl`, and the correction is verifiably inert:
zero of 141 rows changed effective tier, because no closure had that distinction as its deciding
weakest link.

### 7.2 The matrix

`AUDIT.md` is generated from `ledger/` by `audit/build_audit_matrix.py`, never hand-edited, and
regenerates deterministically. It displays, per cell class, both the row's own tier and its
effective tier; the effective column is the one to quote. As of the settled pre-release state, nothing
in the result's closure sits at `agent` or `sketch`; the closure contains the pairwise port
premise, the discharged kernel-conformance row, the upper-bound witness row, and the two open
obligations — continuation abstraction and production prune certificates — and excludes the
general port-theorem sketch. **Twenty-two of the 115 `delta = 4` cells stand at effective `L`,
in twenty classes: exactly two cells (the `s = 3, 4` members of the split `(2,2) j = 2` column)
at own tier `L`, the rest held only by the two open obligations.** The remaining 93 stand at
`receipts` or above; the audit matrix carries the live per-class view.

Ledger coverage: `verify/verify_all.py` prints the live row and checker counts (138 rows at last
run: 48 with offline checkers, 44 bundle-bound, 46 with no checker). Of the 20 cells an outside
party replayed, 16 were signed; two of the four withheld closed after their archives were obtained
and replayed from source; one had a branch signed by fresh replay; one remains unsigned on
provenance (`GAPS.md` §4).

### 7.3 The port-theorem status, and its resolution

An earlier draft carried a genuine internal contradiction: it said the proof was complete as
mathematics while also recording the port theorem as a load-bearing sketch — and an unproved
load-bearing lemma is a mathematical gap, not an evidence gap. The dependency graph said the
sketch row was outside the closure; a source audit said the structural reduction was load-bearing
in the packet cells; the graph had been wrong in exactly this way twice before. The project
declined to resolve the question by picking the convenient side and instead stated the claim in a
form true under either reading.

The resolution is the one the record predicted: **the name covered more than one claim.** The
finite claims — 180 `Q`-orbits all of size 4; the two-shared-classes fact and the overlap wall on
all 720 states; the pairwise boundary-local fact that class-disjoint full boundary-loop supports
force `v = Q(u)`, verified by two independent implementations over the full 518,400-pair and
720-state universes — are proved and machine-verified. The restricted run-cap theorem (runs of
distinct one-block, skip-free, full components, canonical scope) is proved from those facts. The
general claim — a global `Q`-chain across split or multi-block components — is neither proved nor
consumed, and its natural linearized form is refuted by a frozen witness; it remains at `sketch`
as a freestanding conjecture. The settling evidence is a re-derivation of the reset and
block-packet lemmas from the enumerated finite premises by one independent thread, adversarially
audited by a second, which found and repaired four proof and scope gaps in the submitted text
(all inside the premise inventory plus one elementary ribbon lemma) and confirmed that no step
consumes G1 over any beta branch of any affected cell. The audit also surfaced and specified
fixes for a package definition conflict (`eta_rev`), a hidden ledger dependency, and an unsound
composition step in the first submitted prune schema — each recorded rather than silently
repaired. The audit's specified rows and dependency edits are executed and gated in the ledger.

### 7.4 What a shipped archive verifier is worth

Each release's verifier is the producing thread's own code checking its own frozen logs. A pass
proves hash-binding and internal consistency — not an independent replay, and not a regeneration
of the candidate universe. All 21 release archives are staged and hash-bound (127,099,494 bytes)
and every shipped verifier passes here; where an outside party replayed from source, the archive
inventory says so explicitly. One of the 21 supports no ledger row and has not been run; it
carries stage-1 material whose central proof was invalidated by the saturation retraction.

## 8. Defects in releases and tooling that carry no verdict

None of these carries a cell verdict; they are listed so a reader who finds them does not have to
wonder whether we knew.

**Tooling.** `components.Path` splices same-component blocks across weight-3 junctions, corrupting
`B`, `j`, `x` on split-component objects — treat any number it produced for a split-component
object as suspect; the dependent releases carry their own block logic and replay clean. One
certificate script invents a cyclic seam on an open route and is invalid at `x = 0`; the final
archive does not use it. The Hall-shard proof verifies for one profile only. The
`confinement_cells` helper defaults to dropping `l = 0` rows, which produced one wrong published
census. The validator's two remaining blind spots are `GAPS.md` §7.

**Portability.** Five releases have portability defects and two more have distribution defects: a
libstdc++-only include (shimmed in `verify/compat/` rather than patching release source); hardcoded
sandbox paths in one probe script and throughout one "portable" release's checksum targets; a
self-mismatching regenerated bytecode file; an orchestration script that errors after its children
succeed; two releases with no verifier at all, replayed directly instead. A release that builds
only on its author's machine is not a release, and every one of these was invisible to the shipped
checker meant to catch exactly this. This package holds itself to the corresponding rule: tested on
stock Python 3.9 with no virtual environment, no absolute paths in checker commands, and a
portability failure here is a reportable bug.

**Cost figures.** The campaign recorded work, not time: node, state, orientation and record counts,
almost never wall-clock or hardware. `regenerate/README.md` says "not recorded" rather than
estimating. Two calibration facts worth keeping: cost is not uniform across cells and does not
extrapolate (one measured cell came in 14.1× under its earlier estimate while its sibling cost
2.3× more), and this campaign's own size estimates were routinely pessimistic — a job specified as
multi-hour finished in 11 seconds once a parity-aware generator existed. Try the thing before
believing it is too big.

## 9. What would raise the tier

In order of value, with current status:

1. ~~A source audit of the production kernel generator against obligation (O4).~~ **Done** —
   receipt landed, row at `V-orch`, four cells promoted (§6.4).
2. **The finite tests for continuation abstraction (O5)** — scoped containment per interface
   family, seeded from the collided-fibre danger set. The one open item that is a logical
   obligation rather than an evidence shortfall, and now — with fourteen classes held at
   effective `L` by this single row — by far the highest-leverage remaining computation.
3. **Independent replay of the residual `(2,2) j = 2` cells.** After the reopen-repair cycle,
   `s = 5, 6` carry two-implementation full-universe replays and `s = 7, 8` carry the
   prune-evidence bundle; only `s = 3` and `s = 4` remain single-implementation. For `s = 3` no
   download can substitute — the producer shards are gone; the fail-closed recut already covers
   the branch that had the provenance hole.
4. **Recompute and archive the `beta = 0` branch of `(3,1) s = 2 j = 3`** (182,460 overlays, no
   archived source).
5. **Independent regeneration of the pre-clean portfolio set compared by set equality** (risk C's
   recommended certification).
6. ~~Splitting the port theorem's name.~~ **Done as mathematics** (§7.3) — re-derivation
   confirmed under adversarial audit; the corresponding ledger rows are the remaining wiring.
7. **End-to-end regeneration on hardware other than the authors'.**

Better than all seven: a formal proof of the checkers' soundness, or an encoding of the finite
cells into a certified proof format with an independently verified checker — the Schur-number-five
standard. This work does not meet that norm, and says so.

---

## Appendix: artifacts

| path | contents |
|---|---|
| `paper/a6_872.md` | the proof paper |
| `paper/AUDIT_REPORT.md` | this document |
| `paper/references.md` | the bibliography, peer-review status marked |
| `AUDIT.md` | per-cell evidence matrix (own and effective tier), generated, never hand-edited |
| `GAPS.md` | every known gap, with blast radius and closure path |
| `ERRATA.md` | every withdrawn claim and correction |
| `CLAIM.md` | the precise statement and its hypotheses |
| `LITERATURE.md` | priority, attribution, venue and OEIS analysis |
| `README.md` | the front door: verification paths, cheapest-to-disbelieve first |
| `ledger/` | the evidence ledger; `src/ledger.py` validates and re-runs it |
| `math/MATH.md` | the full derivation record |
| `src/`, `verify/` | the checkers; `verify/verify_all.py` is the one command |
| `witnesses/` | Houston's 872, the non-saturated 872, the eight minimal `n = 5` words |
| `archives/` | SHA256SUMS + inventory over the 21 release archives, plus the bulk manifest |
| `audits/` | adversarial reproducers, the clean-room return, the conformance probe |
| `regenerate/` | how each certificate was produced and what it cost |

The release archives and the 872 corpus are not in git; their hashes are, and
`verify/fetch_archives.py` retrieves and hash-checks them. `ledger.py validate` fails if any row
references a path that is neither present nor listed in the bulk manifest. One ledger row cited in
the paper (the defect-frontier result of its §10) lives in the campaign repository with its
checker; it is the only such row, scheduled to move into the package at the next ledger round.
