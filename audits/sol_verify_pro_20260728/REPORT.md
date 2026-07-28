# Sol-C adversarial audit of Pro's F1/BP re-derivation and prune schema

Date: 2026-07-28

## 1. Executive verdict

### Task 1: outcome 1, but not a clean confirmation of the submitted prose

The repaired F1/BP derivation uses only P1--P6 and elementary graph theory.
It does **not** consume G1, the unproved global multi-loop component
linearization. The boundary-local statement actually needed by F1/BP is
confirmed twice:

- the supplied P4 sweep found 720 exact-weight-3, class-disjoint pairs in
  the 518,400-pair universe, all 720 with target exactly `Q(source)`;
- `independent_claim12_ports.py` reconstructed the six virtual-input
  candidates from Appendix A and independently found one class-disjoint
  target per source, always `Q(source)`, over all 720 source states.

This is nevertheless **not** a blanket `CONFIRMED` verdict on Pro's text.
The audit found four defects that must be recorded rather than silently
repaired:

1. **Claim 2 has a proof gap.** The ribbon argument proves one cycle on
   `2 i_H` darts, then asserts one cycle on `i_H` selected incidences without
   identifying the two permutations. The missing elementary lemma is
   `proper successor = phi^2` restricted to one bipartite dart orientation.
2. **The package contradicts itself about `eta_rev`.** The corrected
   definition is `sum_H(r_H-1)=X-kappa+1`; an older live paragraph still says
   `sum_H(b_H-1)`, where current `b_H` means maximal weight-2 blocks.
3. **Claim 14 omits the canonical scope of `pro-L3`.**
4. **Claim 15 cannot iterate an exit-to-virtual-input theorem through
   arbitrary full components.** It is valid only when each intervening
   component has separately proved identity transfer, in particular for the
   one-block, full, skip-free canonical macros used by F2 and the surviving
   cell consumers.

All four repairs stay inside P1--P6 plus elementary reasoning. No new finite
fact and no G1 are required. Therefore the brief's classification is
**outcome 1 after explicit repair**, not outcome 2 or 3.

### Prune schema: not proved

Claim 8's carrier-monotonicity theorem is a **GAP**. After a prune replaces
`alpha(u)` by another carrier `b`, Theorem 8.1's S2 only simulates
`alpha(u) -> alpha(u')`; it gives no transition starting from `b`. The proof
needs a program-point carrier relation that is closed under every
implementation expansion. Claims 9--11 give sound *local* ways to prove
prune preservation once stated against the full state, but they do not fix
Claim 8's composition step.

### No refutation

No mathematical counterexample was found to F1, BP, the local port identity,
or the eight F1-only cell kills. The adverse findings are proof/scope and
specification gaps. No ledger or package file was edited.

## 2. Sources and audit boundary

Abbreviations:

- `CAMP` =
  `/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/superperm_n6`
- `PKG` =
  `/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/a6-872-proof/a6_872_proof_package`
- `AUDIT` = `CAMP/audits/sol_verify_pro_20260728`

The promised files
`a6_review_20260728/pro_returns/PRO_F1_RESPONSE.md` and
`a6_review_20260728/briefs/BRIEF_PRO_F1_PREMISES.md` were not present under
the mounted handoff. Vlad's Pro task `6a68979d-d790-83eb-9937-f52e843d3ce3`
was therefore used to recover the exact Claim 1--15 text. All verdicts below
are supported against mounted package files and reproducible scripts, not
the task's assertions. The two missing files should be added before
publication so the audited text is archival.

The package ledger is treated as source of truth over prose, as instructed.
Existing unrelated changes in both trees were left untouched.

## 3. Per-claim verdicts

`GAP (inherited)` means the local algebra is correct, but the claim's proof
depends on an earlier step that is not proved as written.

| Claim | Verdict | Finding and evidence |
|---|---|---|
| 1. Routing bookkeeping | **GAP** | Pro uses the corrected formulas and weights, which are mathematically correct (`CAMP/docs/MATH.md:2413-2417,5154-5169`; `CAMP/src/components.py:273-313`). But live `MATH.md:1183-1185` still identifies `eta_rev` with `sum(b_H-1)`, contradicting current `b_H/t_H`. `[P6]` is not unambiguous. |
| 2. Reset-good gives one proper ribbon cycle | **GAP** | 2.1 is confirmed: full means all five incidences of each loop are actual edges of `D(P)` (`PKG/paper/a6_872.md:505-516`), so P2 really supplies the selected `K_2,2`. 2.2 proves one `2i_H`-dart face but omits `sigma=phi^2` on the `i_H` class-to-loop darts (`CAMP/pro/theorems/PRO_RESET_PHASE_PACKET.md:173-183`). `check_proper_incidence_cycles.py` corroborates the repaired statement on all 1/15/260 anchored full trees with 1/2/3 loops, but finite examples do not replace the missing general identification. |
| 3. Direct exact-W3 distinct-good boundary | **CONFIRMED** | P4's endpoint types match source physical exit `z` and target physical start `tau2(z')`; its necessary-condition superset is exact W3 plus disjoint boundary-loop class sets (`CAMP/audits/sol_gaps_task_a_20260728/check_pro_reset_ports.py:1-22,162-190`). Both P4 and the fresh Appendix-A construction give `z'=Q(z)` in all 720 legal pairs. |
| 4. Phase graph and edge bound | **GAP (inherited)** | The case split, corridor accounting, and connectivity scan are correct after Claim 2 is repaired. The flagged 4.4 endpoint is well typed: every block begins at `tau2(z_in)` with `z_in in Z_H`, so the target virtual input is already a target cut state (`CAMP/pro/theorems/PRO_RESET_PHASE_PACKET.md:210-240,296-318`). No entry+exit enlargement or extra E1 edge is needed. As written, however, the construction still relies on Claim 2's unproved incidence-cycle conclusion. |
| 5. BP | **GAP (inherited only)** | Once Claim 2's `phi^2` bridge is inserted, distinct simple-path cut states and four states per Q-orbit give `sum_good t_H <= 4(1+h+eta)` exactly as claimed (`CAMP/docs/MATH.md:5186-5208`). No G1 is used. The verdict is GAP only because the submitted proof imports Claim 2. |
| 6. Reset/F1 and BP refinement | **GAP (inherited only)** | The algebra is exact: `kappa<=5Delta+beta+4e+4`, `kappa=24-4l+Delta+beta`, `Delta+delta>=5`, and `J_good<=4(Delta+delta-5)`. `p6_arithmetic.py` checks every small integer branch and 13,009 component words. This claim inherits Claims 1/2/5's written-proof gaps. |
| 7. Premise dependency audit | **CONFIRMED** | The repaired proof uses P1, P2, P4, P5, P6, and the elementary `phi^2` ribbon lemma. P3, H2-prime/H2', pro-L3, and G1 are not needed for F1/BP. |
| 8. Carrier-monotonicity theorem | **GAP** | S2 is quantified only from `alpha(u)` to `alpha(u')` (`PKG/paper/a6_872.md:1114-1128`). After PM retains a different carrier, the induction has no expansion-closure hypothesis for it. Definition 5.14 supplies continuation carrying, not the missing step-closed relation (`PKG/paper/a6_872.md:712-725`). |
| 9. SUB | **CONFIRMED as a local PM lemma** | Exact `Cont#(a) subseteq Cont#(b)` for a final-kept same-site dominator implies PM. The proof must cover full downstream state and every later transition; projected-key equality alone is not evidence of the premise. This local lemma does not repair Claim 8's inter-stage composition. |
| 10. INV | **CONFIRMED as a local PM lemma** | If every live carrier satisfies the invariant, removing violators preserves a carrier. Pro correctly requires the predicate on every post-replacement carrier, not only `alpha(u)`. |
| 11. BND, checklist, template | **CONFIRMED as local criteria/evidence forms** | A lower/upper bound quantified over every completion is a valid invariant prune. The checklist would expose the recorded errors only if its universe is independently specified and its bound direction is proved, rather than copied from the already-pruned generator. |
| 12. Boundary-local full/full theorem | **CONFIRMED** | Appendix A gives `O(z)=(z4,z5,z6)`, `I(z')=(z'3,z'4,z'5)`, and `Lambda(z)=genLoop(shift z)` (`PKG/paper/a6_872.md:558-585,1484-1497`). The independent script enumerates all six `I(z')=O(z)` candidates for each source and finds the unique class-disjoint target `Q(z)` for 720/720 states. Component topology never enters. |
| 13. Rejection of global split-component linearization | **CONFIRMED** | The frozen full two-loop tree has a proper ten-incidence cycle split 6+4 with cuts in different P-orbits (`PKG/ERRATA.md:45-64`). Same-component splices are E1/`eta_int` events, not Q-transitions. |
| 14. One-block full identity transfer | **GAP** | The transfer calculation is correct: pro-L3 gives exit `P^{d_H}(z)`, hence `z` when `d_H=0`. But the paper states pro-L3 inside first-occurrence canonical normal form and explicitly warns the metric version is false (`PKG/paper/a6_872.md:605-626`; `CAMP/docs/MATH.md:4145-4154`). Claim 14 says “arbitrary” without this qualifier. |
| 15. Arbitrary-full run cap and P3 wall | **GAP** | Claim 12 maps a source **exit** to the target **virtual input**. Iteration needs target input = target exit, which Claim 14 provides only for a one-block full canonical macro. Fullness or distinct component identity alone does not provide it. The package itself records the unrestricted multi-loop chain as unproved (`PKG/paper/a6_872.md:1280-1296`). The restricted one-block run cap and P3 wall pass `verify_f2_proof.py`; the arbitrary-topology wording does not. |
| Eight-cell table | **CONFIRMED** | All eight rows have `Delta+delta` equal to 3 or 4 and are killed independently of beta; see Section 6 and `p6_arithmetic.py`. |
| Schema theorem overall | **GAP** | Claim 8 does not compose prunes with expansions. Claims 9--11 remain usable per-prune proof rules after the program-point simulation repair in Section 8. |

No claim is marked `REFUTED`: the audit has no counterexample to the
underlying local theorems, and the invalid general Claim 15 proof does not
itself exhibit a counterexample to its conclusion.

## 4. V1: P6 conformance table

| P6 use | What Pro needs | Package text | Verdict |
|---|---|---|---|
| Eta decomposition and weights | `eta=e-beta=eta_conn+eta_int+eta_rev`; crossing `w-3`, same-component `w-2`, no residual | Appendix A states the split (`PKG/paper/a6_872.md:1448-1469`). The weights and their exact reconciliation with maximal blocks are at `CAMP/docs/MATH.md:5154-5169`. | **CONFIRMED mathematically** |
| `eta_rev` identity | `eta_rev=X-kappa+1=sum(r_H-1)` | Corrected text: `CAMP/docs/MATH.md:2413-2417`; implementation and bug note: `CAMP/src/components.py:273-313`. Stale conflict: `CAMP/docs/MATH.md:1183-1185` says `sum(b_H-1)`. | **GAP in package conformance** |
| Component gradings | `sum d_H=Delta`, `sum beta_H=beta` | Proposition 5.1 gives the additive grading and proves the deficiency sum (`PKG/paper/a6_872.md:505-530`). | **CONFIRMED** |
| Component coordinate | `kappa=v-s+beta`, then `24-4l+Delta+beta` | Appendix A has `beta=s-v+kappa`, `v=24+l`, `Delta=5l-s` (`PKG/paper/a6_872.md:1448-1467`). | **CONFIRMED** |
| reset-good and `h` | Good iff `beta_H=0` and every loop degree is 5; `h` counts the complement | The release theorem uses exactly this definition (`CAMP/pro/theorems/PRO_RESET_PHASE_PACKET.md:5-26`; `CAMP/docs/MATH.md:4348-4364`). Appendix A distinguishes `h_reset` from `h_exc` (`PKG/paper/a6_872.md:1511-1519`). | **CONFIRMED** |
| pro-L3 | one block + skip-free gives interval macro with exit `P^{d_H}(z)`; no extra beta/locality/surplus hypothesis | Ledger statement: “`t_H=1 + skip-free ==> interval macro A_q(z) with exit P^q(z), q=Delta_H -- needs neither beta_H=0 nor any local-surplus bound`” (`PKG/ledger/lemmas.json:604-617`). Paper Theorem 5.8 agrees but is canonical (`PKG/paper/a6_872.md:605-626`). | **Shape CONFIRMED; Claim 14 scope GAP** |
| A.4 ports | `O(z)=(z4,z5,z6)`, `I(z)=(z3,z4,z5)`, `Lambda(z)=genLoop(shift z)`; exact W3 `I(z')=O(T_g(z))` | Definitions 5.3--5.6 and Appendix A.4 (`PKG/paper/a6_872.md:558-591,1484-1503`). At a full source `g=0`, so `T_0(z)=z`. | **CONFIRMED** |

The stale `eta_rev` line is not cosmetic. For the maximal-block word
`H,H` with a weight-3 internal boundary, current semantics give
`t_H=2`, `r_H=1`, `eta_int=1`, `eta_rev=0`. Reading the stale line with
current `b_H=t_H` gives `eta_rev=1` and double-charges the splice.

There is a related implementation trap: `CAMP/src/components.py:258-267`
constructs `Path.blocks` by consecutive component colour, not by maximal
weight-2 adjacency. `sanity_p6_objects.py` therefore reconstructs maximal
blocks from edge weights before computing `t_H`.

## 5. V2: the structural cruxes

### 5.1 Claim 2.1 is incidence-correct

`D(P)` has one edge per actual path arc, not per ambient design incidence.
Fullness means every incidence of each selected loop is present
(`PKG/paper/a6_872.md:503-516`). Thus P2's two common class vertices and
two full loop vertices form an actual selected `K_2,2`, forcing
`beta_H>=1`. There is no design/path conflation.

### 5.2 Claim 2.2 needs the missing dart bridge

Let `phi` be the ribbon boundary permutation on both orientations of the
incidence edges. The standard leaf-insertion argument proves that `phi` is
one cycle of length `2i_H`. The path's proper successor `sigma` acts on the
`i_H` class-to-loop oriented incidences. With the natural cyclic orders used
by the package,

```
sigma = phi^2 restricted to the class-to-loop darts.
```

Because the graph is bipartite, `phi` alternates orientations; the square of
one `2i_H`-cycle restricts to one `i_H`-cycle on each orientation. This
single sentence closes the factor-of-two gap. It must be stated and its
cyclic-order convention matched to the proper move.

The release checker's 3,258 abstract ribbon embeddings verify only the
one-face dart fact. The audit's `check_proper_incidence_cycles.py` instead
calls the exact proper-incidence map and confirms one cycles of lengths
5, 10, and 15 on all 1, 15, and 260 anchored full trees through three
loops. This is corroboration, not the universal proof.

### 5.3 The flagged virtual-input endpoint is valid

A cut removes

```
physical exit z_in -> physical start tau2(z_in).
```

Every block starts at `tau2(z_in)` and ends at another cut state, with both
cut states in `Z_H` (`CAMP/pro/theorems/PRO_RESET_PHASE_PACKET.md:210-240`).
At a boundary from source exit `z` to target start `tau2(z')`, the target
virtual input `z'` is therefore already in `Z_H'`. Its Q-orbit is a vertex
of `Omega_H'`. The old proof states the same fact at its connectivity call
site (`:296-310`).

Do not redefine `Omega_H` as separately labelled entries and exits. They
are the same cut permutations. The existing
`|Omega_H|<=|Z_H|=t_H` and E1 cost `<=t_H-1` survive unchanged.

## 6. V3: accounting, arithmetic, eight cells, and real objects

### 6.1 Boundary and corridor accounting

- A block is maximal under weight-2 joins
  (`PKG/paper/a6_872.md:1439-1446`), so no boundary between maximal blocks
  can have weight 2.
- A same-component boundary of weight `w>=3` contributes `w-2>=1` to
  `eta_int`; therefore `sum_H(t_H-r_H)<=eta_int`.
- `eta_rev=sum_H(r_H-1)` splits exactly over good and bad components.
- Every internal bad corridor contains at least one bad-component run, so
  the corridor count is at most
  `sum_bad r_H=h+eta_rev^bad`.
- Boundary cases are disjoint when “a bad block intervenes/touches” is
  handled first: bad corridor; same good component; distinct good
  components at weight 3; distinct good components at weight at least 4.
  A boundary is therefore neither missed nor charged to both E2 and E3.

`p6_arithmetic.py` exhausts 13,009 surjective component words of length at
most seven, all good/bad colourings and boundary weights 3--6. It found no
failure of the fragmentation, corridor, or case-partition identities.

### 6.2 Algebra

From BP and `g=kappa-h`,

```
kappa <= 5h + 4(eta+1).
```

The component gradings give `h<=Delta+beta`; with `eta=e-beta`,

```
kappa <= 5Delta + beta + 4e + 4.                    (18)
```

The coordinate identity is

```
kappa = 24 - 4l + Delta + beta.                     (19)
```

Comparison cancels beta and yields

```
Delta + delta >= 5.                                 (F1)
```

Similarly,

```
kappa + J_good <= 5h + 4(eta+1)
J_good <= 4(Delta+delta-5).                          (20)
```

The cancellation is symbolic; it does not select a beta branch.

### 6.3 Eight F1-only cells

| `(e,l,s,j)` | `Delta=5l-s` | `delta=e+l` | sum | F1 result |
|---|---:|---:|---:|---|
| `(2,1,4,2)` | 1 | 3 | 4 | killed for every beta |
| `(2,1,5,2)` | 0 | 3 | 3 | killed for every beta |
| `(3,1,5,1)` | 0 | 4 | 4 | killed for every beta |
| `(3,1,5,2)` | 0 | 4 | 4 | killed for every beta |
| `(3,1,5,3)` | 0 | 4 | 4 | killed for every beta |
| `(2,2,10,1)` | 0 | 4 | 4 | killed for every beta |
| `(2,2,10,2)` | 0 | 4 | 4 | killed for every beta |
| `(1,3,15,1)` | 0 | 4 | 4 | killed for every beta |

### 6.4 Real-object sanity

`sanity_p6_objects.py` checked seven strict covering simple paths:
Houston 872, the campaign 873, one retained 872 from each of the `e0_l5`,
`e1_l4`, and `e2_l3` strata, and two further 872 samples. Every object
satisfied the eta decomposition, `h<=Delta+beta`, reset R1, BP, F1, and
(20).

Anchors:

- Houston: `kappa=4`, component loop counts `[1,1,2,25]`, `h=0`,
  `eta=0`, `sum_good t_H=4=4(1+h+eta)`.
- 873: `kappa=24`, `h=0`, `eta_conn=6`,
  `sum_good t_H=24=4(1+h+eta)`.
- the `e1_l4` sample exercises `h=1`, `Delta=2`, `eta_conn=1`.

This corpus is non-discriminating for the delicate definitions: none of the
seven objects has nonzero `eta_int` or `eta_rev`. The result is a sanity
check, not empirical proof of the corrected internal/revisit accounting.

## 7. V4: P4 semantics, fresh Claim 12 check, P3, and Claim 15

### 7.1 P4's universe matches Claim 12

The supplied checker explicitly types:

- source = block physical exit `z`;
- target physical start = `tau2(z')`, so `z'` is the virtual input cut;
- boundary weight exactly 3;
- boundary loops `Lambda(z), Lambda(z')`;
- distinct reset-good components imply disjoint full loop-class supports.

See
`CAMP/audits/sol_gaps_task_a_20260728/check_pro_reset_ports.py:1-22,124-190`.
The superset reduction is valid for arbitrary component topology: every
actual boundary must satisfy these local necessary conditions, while no
component generator is used.

Fresh rerun:

```
ordered pairs                         518400
exact W3 pairs                          4320
exact W3 + class-disjoint                720
same Q-orbit                             720
exactly target=Q(source)                 720
counterexamples                            0
```

One checker-contract defect remains in the **campaign copy**: it computes
`exactly_q_of_source` but returns success using only the “same Q-orbit”
counterexample list and does not compare `expected_output.json`
(`:215-287`). The in-package registered copy has since added a complete
expected-JSON comparison
(`PKG/audits/sol_gaps_task_a_20260728/check_pro_reset_ports.py:285-302`).
Thus the current ledger registration is fail-closed, but the canonical
campaign artifact named in the brief should be synchronized.

### 7.2 Fresh independent derivation

`independent_claim12_ports.py` imports neither P4 nor package port code. For
each `z in S_6`, it constructs all six states satisfying `I(z')=O(z)`,
rebuilds marked-loop incidence, and verifies:

```
six virtual-input candidates                  720/720
all six induce exact-W3 physical starts       720/720
two same-marker candidates                    720/720
one class-disjoint candidate                  720/720
that candidate is Q(z)                        720/720
failures                                            0
```

The checked expected JSON makes any full-output drift fail closed.

This computation also proves the slightly broader pairwise fact needed by
F1++: adjacency in the original chronology is unnecessary once
`I(v)=O(u)` and the two full boundary-loop supports are class-disjoint.

### 7.3 P3 and the valid run scope

`PKG/src/port_theorem.py` and `PKG/src/verify_f2_proof.py` both pass:
180 Q-orbits of size four, one legal disjoint successor, and the
four-full support profile `(3,3,5,5,5,5)` on all 720 states.

The run iteration is valid when every component is a one-block full
canonical macro:

1. pro-L3 gives input=exit because `P^{d_H}=P^0=id`;
2. the pairwise local port lemma gives the next input `Q(exit)`;
3. hence exits iterate Q;
4. simple-path distinctness and `Q^4=id` cap the run at four;
5. P3 supplies the support wall.

It is not valid for arbitrary split or multi-block full components. That is
the exact correction to Claim 15.

The paper copy still says the `(1,0,j=1)` anomaly branch is not separately
verified (`PKG/paper/a6_872.md:1591-1598`), whereas the source-of-truth
ledger now records a later analytic closure in
`PKG/ledger/lemmas.json:482-491`. Publication prose should be synchronized;
neither version licenses Claim 15's arbitrary-component wording.

## 8. V5: prune-schema logic

### 8.1 Failure in Claim 8

Theorem 8.1's S2 is:

```
raw u -> u'  implies  alpha(u') is reachable from alpha(u).
```

Claim 8's prune obligation can retain an arbitrary `b` carrying `u`.
The proof then says S2 supplies a carrier for `u'`, but S2 has no premise
about transitions from `b`. Moreover, “carries every continuation of `u`”
is not proved to be preserved by one literal implementation expansion into
a single carrier of every continuation of `u'`.

The exact repair is a relation `R_i(u,a)` at every implementation program
point, including sites inside expansion loops, with four obligations:

1. **Initialization:** every raw initial prefix has an `R_0` carrier.
2. **Expansion closure:** if `R_i(u,a)` and raw `u -> u'`, some implemented
   successor `a'` reachable from `a` satisfies `R_{i+1}(u',a')`.
3. **Prune preservation:** for every `R_i` carrier in every reachable
   pre-prune frontier, at least one retained record remains an `R_i`
   carrier. A SUB prune may change the carrier.
4. **Acceptance:** a complete raw object carried at the terminal point
   reaches an accepted record.

Induct over the literal interleaving of expansions and prunes. A
non-functional relation is harmless because each step is existential.

Replace “every frontier that can reach the site” with “every pre-prune
frontier reachable under the already installed earlier prunes and satisfying
the declared incoming invariant.” This makes production order and earlier
prunes part of the proof.

### 8.2 Claims 9--11

- **SUB:** sound if every dropped record has a final-kept same-site
  dominator whose *full downstream abstract language* includes its language.
  A simulation over every downstream read proves the inclusion.
- **INV:** sound if every live `R_i` carrier satisfies the invariant, or all
  earlier replacements preserve it.
- **BND:** sound if the lower/upper bound is valid for every completion, the
  resource cannot be refunded, the cap has the exact cell scope, and the
  code's strict/non-strict comparison matches.

These are valid ways to establish obligation 3 above. They are not a
replacement for obligations 1, 2, and 4.

### 8.3 Concrete production SUB prune and O6

`CAMP/pro/r0r1/superperm_certificate_pipeline/general_kernel_generator.py`
defines a frozen `_State` containing root, loop/class/edge masks, beta and
delta (`:105-112`). Each intermediate frontier is a `set[_State]`
(`:219-222`) and successors are inserted with `next_levels.add(ns)`
(`:251-281`). Two construction orders reaching the same full `_State` are
deduplicated.

The dropped duplicate can have a nonempty continuation; it is safe because
the retained record is equal in every future-read field. This is SUB by
mutual language inclusion, not a dead-state prune. It concretely proves
that paper O6's current “every dropped record has empty continuation”
wording (`PKG/paper/a6_872.md:1172-1179`) is too narrow.

### 8.4 ERRATA regression

- The proper-only relaxation that omitted 1,840 tuples
  (`PKG/ERRATA.md:88-98`) is caught only by an independently specified raw
  transition alphabet and set-equality/coverage witness. Running the
  checklist over the already narrowed generator would not catch it.
- The recorded under-generating deficiency prune
  (`PKG/ERRATA.md:175-195`) is caught by BND only if every rejected raw
  fibre has a correctly directed universal bound. Small-budget agreement
  is not a proof.

The checklist names both hazards. Claim 8's repaired program-point
simulation is what makes the completed checklist a sound theorem.

## 9. V6: consumer scope

| Consumer | Actual use | Audit result |
|---|---|---|
| `lemma:pro-reset`, `lemma:block-packet` | Local actual distinct-good exact-W3 boundary; same-component cuts are joined by E1 | **Covered by Claim 12/P4 after Claim 2 repair; no G1.** |
| `lemma:F2-proof` | Chains of one-block incidence-tree macros at exact-W3 boundaries (`PKG/paper/a6_872.md:1566-1589`) | **Covered by canonical Claim 14 + restricted Claim 15 + P3; no G1.** |
| `cellclass:d4-delta1-exactboundary` | BP equality forces `J_good=0`; every good component has one block, so each good run has valid Q iteration and P3 wall (`PKG/ledger/cells.json:179-201`) | **Mathematically covered; no G1. Ledger should directly depend on the restricted run/wall lemma.** |
| `cellclass:d4-l1s2j3-f1pp` | Across a one-block deficient component, its two physical port equations collapse to `O(u)=I(v)`; the endpoint full loops then need `v=Q(u)`, followed by a one-block good run (`PKG/ledger/cells.json:279-303`) | **Not literally an actual adjacent full/full boundary, but already covered by the broader pairwise finite lemma proved by P4 and this audit. Add that named dependency. No G1.** |
| `cellclass:d4-l1s3j3-delta2` | Phase-cactus reduction recorded as BP-dependent | **No G1, but the ledger has a hidden dependency defect: its note says BP is load-bearing while deps at `PKG/ledger/cells.json:317-322` omit `lemma:block-packet`.** |
| `finding:no-phase-transport` and historical Q/port findings | Prohibit global anomalous/split-component phase transport | **Negative safeguards, not positive consumers. Keep them visible.** |

For the F1++ collapsed pair, `J_good=0` ensures a good component cannot
appear on both sides as two blocks; the endpoint good components are
distinct, so their full boundary-loop supports are class-disjoint. The
fresh pairwise script therefore supplies exactly the missing inference.
This is a theorem-naming/dependency repair, not a new finite obligation.

The current `cellclass:d4-l1s2j3-f1pp` row remains tier `receipts` because a
separate beta-zero `h=3,J_good=1` sweep has no archived source/receipt
(`PKG/ledger/cells.json:288-303`). That evidence gap is independent of G1
and is not cured by this port audit.

## 10. Exact ledger and publication edits proposed

Sol-A should make these changes; this audit made none.

### 10.1 New/split mathematical rows

1. Add `lemma:proper-ribbon-incidence-cycle`:

   > For a reset-good incidence component, with the package's natural class
   > and loop cyclic orders, the proper-successor permutation is
   > `phi^2` on one dart orientation. Since the ribbon tree face permutation
   > `phi` is a single `2i_H`-cycle, proper successor is a single
   > `i_H`-cycle.

   Depend directly on the skip/full-tree premises. Register
   `check_proper_incidence_cycles.py` as bounded corroboration, not as the
   universal proof.

2. Rename or broaden `lemma:pro-reset-l4-premise` to
   `lemma:full-port-pair-Q`:

   > For any ordered states `(u,v)` with `I(v)=O(u)` and class-disjoint full
   > boundary-loop supports, `v=Q(u)`.

   Actual adjacent distinct-component boundaries are a corollary. Register
   both the corrected in-package 518,400-pair checker and
   `independent_claim12_ports.py` with its expected JSON.

3. Add `lemma:oneblock-full-q-run-wall`:

   > In first-occurrence canonical scope, a chronological run of distinct
   > one-block, skip-free, full components at exact-W3 boundaries has exits
   > `Q^i(z)`, length at most four, and the P3 successor-overlap profile
   > `(3,3,5,5,5,5)`.

   Dependencies: pro-L1/pro-L2/pro-L3, `lemma:full-port-pair-Q`, P1, and a
   separately named P3 finite row. Do not state it for arbitrary full
   components.

4. Keep `gap:port-theorem-sketch` at `sketch`. Its statement should retain
   the unproved global split/multi-block G1 and explicitly say that F1, BP,
   F2's one-block branch, and the repaired cell consumers do not consume it.
   Do not retire the historical row.

### 10.2 Dependency edits

- `lemma:pro-reset` and `lemma:block-packet`: add direct dependencies on
  `lemma:proper-ribbon-incidence-cycle` and
  `lemma:full-port-pair-Q`; redundant fail-closed edges are appropriate.
- `lemma:F2-proof`: add `lemma:oneblock-full-q-run-wall`.
- `cellclass:d4-delta1-exactboundary`: add
  `lemma:oneblock-full-q-run-wall` and the P3 finite row.
- `cellclass:d4-l1s2j3-f1pp`: add `lemma:full-port-pair-Q` and the restricted
  run row; keep the existing receipt/continuation gaps.
- `cellclass:d4-l1s3j3-delta2`: add the currently hidden
  `lemma:block-packet` dependency.

### 10.3 Definition and prose edits

- Replace `CAMP/docs/MATH.md:1185` with the run-based
  `eta_rev=sum_H(r_H-1)=X-kappa+1`; define
  `J_int=sum_H(t_H-r_H)` separately. Add the three exact eta weights to
  Appendix A.2.
- Rename or document `components.Path.blocks` as component runs; do not let
  it supply paper `t_H` without weight-based reconstruction.
- State pro-L3's canonical scope in its ledger statement, not only through
  dependency edges.
- Add the `sigma=phi^2` sentence to the ribbon proof and
  “`z' in Z_H'` by the incoming-cut definition” to Claim 4.4.
- Replace Claim 15 by the restricted one-block theorem.
- Synchronize the campaign P4 checker with its fail-closed in-package copy.
- Synchronize Appendix C.2's anomaly caveat with the later ledger closure.

### 10.4 Prune schema

- Do not register Claim 8 as proved.
- Add a revised schema row with the four program-point relation obligations
  from Section 8.
- Rewrite O6 as “no live raw prefix loses every carrier,” with SUB, INV,
  and BND as per-site proof categories.
- Require one filled certificate per production prune, including exact
  call site/order, incoming invariant, all future-read state, final-kept
  dominator or universal bound, and an independent raw universe where a
  finite check is used.

## 11. Scope and evidence issues Pro missed

1. The live `eta_rev` documentation conflict makes `[P6]` ambiguous even
   though Pro selected the corrected formula.
2. The dart/incidence factor of two is not checked by the 3,258 abstract
   ribbon-face tests.
3. Claim 14 silently broadens canonical pro-L3 to unrestricted objects.
4. Claim 15 conflates target input with its later exit.
5. The F1++ collapsed-port use needs the pairwise form of P4, not merely an
   “actual boundary” citation.
6. `cellclass:d4-l1s3j3-delta2` omits its stated BP dependency.
7. The campaign and package copies of the P4 checker have different
   fail-closed behavior.
8. The paper and ledger disagree on the F2 anomaly branch's current status.
9. `Path.blocks` does not implement current maximal-weight-2 block
   semantics.
10. The seven retained real-object tests all have
    `eta_int=eta_rev=0`, so they do not exercise the delicate accounting.
11. O6's empty-continuation wording excludes ordinary safe dedup, while
    Claim 8's proposed replacement does not compose with expansion.
12. The missing archival Pro response and premise files make exact
    third-party text comparison impossible without the original task.

## 12. Reproduction and artifacts

Compact run results are in `verification_runs.json`. Audit-owned scripts:

- `independent_claim12_ports.py`
- `independent_claim12_ports.expected.json`
- `check_proper_incidence_cycles.py`
- `check_proper_incidence_cycles.expected.json`
- `p6_arithmetic.py`
- `sanity_p6_objects.py`

Principal commands:

```text
cd CAMP/audits/sol_verify_pro_20260728
python3 independent_claim12_ports.py
python3.12 check_proper_incidence_cycles.py
python3 p6_arithmetic.py
python3 sanity_p6_objects.py

cd CAMP/audits/sol_gaps_task_a_20260728
python3 check_pro_reset_ports.py

cd CAMP/pro/theorems/pro_reset_release
python3 verify_pro_reset.py

cd PKG
python3 src/verify_pro_l3.py
python3 src/port_theorem.py
python3 src/verify_f2_proof.py
```

Every command above exited zero in this audit. `SHA256SUMS` binds the final
report, scripts, expected outputs, and compact run record.
