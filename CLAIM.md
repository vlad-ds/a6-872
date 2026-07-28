# The claim, exactly

This file states what is asserted, what it is built on, and which of those inputs are proved here
and which are assumed. The derivation record is `math/MATH.md`; the per-cell evidence is
`AUDIT.md`; the reasons to disbelieve are `GAPS.md`.

---

## 1. Definitions

Fix an alphabet of `n` symbols. A **superpermutation** on `n` symbols is a string over that
alphabet containing all `n!` permutations as contiguous substrings. `a(n)` is the length of a
shortest superpermutation. The known values are

```
a(1) = 1,  a(2) = 3,  a(3) = 9,  a(4) = 33,  a(5) = 153.
```

Before this work the published interval was `868 <= a(6) <= 872`: the lower bound is the
Anonymous–Houston–Pantone–Vatter bound `n! + (n-1)! + (n-2)! + n - 3 = 867` improved by one by
Houston and Tadewaldt; the upper bound is Houston's 2014 witness.

## 2. The theorem

> **Theorem.** `a(6) = 872`.

It has two halves, and only one of them is ours.

## 3. The upper bound is an input, not a result

`a(6) <= 872` is Robin Houston's 872-symbol word of 2014 (arXiv:1408.5108), found by encoding the
problem as an asymmetric travelling-salesman instance. The word is `witnesses/houston_872.txt`;
`witnesses/verify_witnesses.py` confirms in seconds, from the standard library alone, that it has
length 872 and contains all 720 permutations of `123456`. That is the whole upper bound.

## 4. The lower bound: what is being proved

A shortest superpermutation corresponds to a minimum-weight Hamiltonian path in the digraph on the
720 permutations with `weight(s,t) = 6 - overlap(s,t)`, and covering walks shortcut to covering
**simple** paths without increasing length (`lemma:R1`). Improper edges are allowed; nothing is
assumed about properness.

For a covering simple path `P`, write `v` for the number of entered marked loops and `l = v - 24`;
`e` for the total per-edge defect summed over the path; `r` for the residual class count. Then

```
length = 867 + e + r + l,      and      r = 0 unconditionally
```

(`math/MATH.md` §8.8, Claim 8.8.2). Hence `length = 867 + e + l`, and with `delta := e + l`,
emptying the levels `delta = 1, 2, ..., d` cumulatively proves `a(6) >= 868 + d`.

The `delta = 0` level needs no search: `delta = 0` forces `e = l = 0`, hence `j = 0`, and filter
`F2` kills it outright (`kappa = 24` against `4(Delta + e + 1) = 4`; `src/verify_f2_proof.py`
prints that line offline). So `a(6) >= 868` is re-derivable here in a fraction of a second and does
not rest on the informally published argument.

**`a(6) = 872` is exactly the statement that `delta = 4` is impossible**, on top of the three
levels below it.

| level | statement it closes | cells |
|---:|---|---:|
| `delta = 1` | `a(6) >= 869` | 8 |
| `delta = 2` | `a(6) >= 870` | 26 |
| `delta = 3` | `a(6) >= 871` | 60 |
| `delta = 4` | `a(6) >= 872`, the theorem | 115 |
| | **total** | **209** |

209 is the total across `delta = 1..4`; the `delta = 4` level alone is 115. Do not conflate the two
numbers.

## 5. The confinement theorem, and why the list of cells is finite

At `n = 6` there are 144 marked loops, each holding 30 permutations, each permutation lying in 6 of
them: a 6-fold covering design. Decompose `P` into maximal runs of weight-1 edges (**arcs**) and set
`s = R - 120` for `R` the number of arcs, `Delta = 5l - s`, `B` the number of maximal weight-2
blocks, `x` the total excess of inter-block boundary weights over 3, `j = B - (v - s)`. Let `D(P)`
be the bipartite incidence graph on the 120 rotation classes and the `v` entered loops, one edge
per arc, with `kappa` components and cycle rank `beta`.

> **Theorem (block and component confinement).** Every maximal weight-2 block of `P` lies entirely
> inside one connected component of `D(P)`. Hence `B >= kappa`.

With `|E(D)| = 120 + s` and `|V(D)| = 120 + v`, Euler's formula gives

```
B  >=  kappa  =  v - s + beta,        B = v - s + j,        x = e - j,        0 <= j <= e.
```

A cell is a tuple `(e, l, s, j)` with `0 <= j <= e` and `0 <= s <= 5l`; `Delta`, `B` and `x` are
then determined. The number of cells at a given `(e, l)` is `(e + 1)(5l + 1)`, and summing over
`e + l = delta` gives the table above. The proof of the theorem is four lines
(`math/MATH.md` §8.22.1). The identities hold at equality on Houston's witness, which has `s = 25`
and a single 125-arc block spanning 25 loops, where the theorem predicts `B = v - s = 4` exactly;
an independent clean-room recomputation of these coordinates reproduces them.

**Proving the theorem means proving all 209 cells empty.** `AUDIT.md` has the per-cell matrix, and
`src/verify_d4_priced.py` checks that the closed classes *partition* the enumerated universe rather
than merely agreeing on totals.

---

## 6. Proved here

Every row has a checker in this package. Rows marked `(bundle)` have a checker that arrives with
`verify/fetch_archives.py`; the rest run offline from a bare clone.

| input | where | tier | checker |
|---|---|---|---|
| covering walks shortcut to covering simple paths | `lemma:R1` | `V-orch` | `src/test_superperm.py` (bundle) |
| `r = 0`, hence `length = 867 + e + l` | `math/MATH.md` §8.8 | | `src/test_superperm.py` (bundle) |
| the split tax `R <= 5v`, hence `s <= 5l`, hence `Delta >= 0` | `math/MATH.md` §8.8 | | proved twice, once with no covering hypothesis |
| the block identity `B + x = v - s + e` | `math/MATH.md` §8.21.1 | | arithmetic on path weight only |
| confinement `B >= kappa = v - s + beta` | `thm:confinement` | `V-2impl` | `src/test_superperm.py -k confinement` (bundle) |
| the `M(B)` interval-gap chain table, `B = 0..20` | `table:M` | `V-2impl` | `src/test_superperm.py` (bundle); `M(0..10)` re-derived offline by `src/verify_d4_priced.py` |
| filter F1 `Delta + delta >= 5` | `lemma:pro-reset`, `lemma:F1F2` | `V-orch` | `verify_pro_reset.py` (bundle) |
| filter F2 `3Delta + 4delta + 5(j - beta) >= 20` | `lemma:F2-proof` | `V-orch` | `src/verify_f2_proof.py` |
| the finite port facts consumed by F1 and F2 | `src/port_theorem.py`, `lemma:pro-reset-l4-premise` | `V-orch` | `src/port_theorem.py`; `audits/sol_gaps_task_a_20260728/check_pro_reset_ports.py` |
| the 209-cell partition, per level, as a partition | `cellclass:d4-priced` and the ownership map | `V-orch` | `src/verify_d4_priced.py` |
| `beta <= s - 1` for `s > 0`, and `beta <= s - mu` in general | `gap:beta-le-s-minus-1` | `V-orch` | `src/verify_beta_le_s_minus_1.py` |
| an empty set at any reached refinement stage is conclusive | `thm:refinement-zero-soundness` | `V-orch` | `src/verify_refinement_zero.py` |

**On `beta <= s - 1`.** From `kappa = v - s + beta` we get `s - beta = v - kappa = sum_H (m_H - 1)`
with `m_H` the number of entered loops in component `H`. If `beta > 0`, some component carries a
cycle; a one-loop component is a star in the loop-class incidence graph, hence acyclic, so that
component has `m_H >= 2`, giving `beta <= s - 1`. With `mu` the number of multi-loop components the
same identity gives `beta <= s - mu`. At `s = 0` the correct statement is `beta = 0`. The one
property of the object this proof consumes — that the incidence graph is **simple** — is checked
exhaustively: all 144 marked loops have 5 generators mapping to 5 distinct classes, zero
multi-edges, and every class lies in exactly 6 loops.

**On the finite port facts.** `Q(z) = z1 z2 z4 z5 z6 z3` has order 4 with exactly 180 orbits, all
of size 4; `genLoop(y)` and `genLoop(shift(y))` share exactly two rotation classes (720/720); each
oriented triple lies in exactly 6 marked loops with the same-marker mate the unique class-disjoint
one (120/120); and over all 518,400 ordered cut-state pairs, the 720 exact-weight-3 good-to-good
pairs with class-disjoint boundary-loop incidence all have target exactly `Q(source)`, with zero
exceptions — established for arbitrary multi-loop reset-good components. These finite facts are
what the filter derivations consume. What they do not establish is the general multi-loop Q-chain
relation; see §7.1.

## 7. Assumed, not proved here

These are the inputs a referee should treat as hypotheses.

### 7.1 The general port theorem is open; the finite premise is not

The port theorem's general form asserts a chain relation making the break states of consecutive
full components differ by `Q` for arbitrary components. That general form (gap **G1**) remains
open — and, decisively, **unconsumed**: an independent re-derivation of `lemma:pro-reset` and
`lemma:block-packet` from the enumerated finite premises, adversarially audited by a second
independent thread (which found and repaired four proof and scope gaps in the submitted text),
confirms that F1, BP, and every affected cell consume only the exhaustively checked finite facts
of §6 plus elementary lemmas, over every beta branch. The run-cap consequence is proved in the
restricted scope the reductions use (runs of distinct one-block, skip-free, full components,
canonical scope) and is not claimed for arbitrary full components, where the natural linearized
strengthening is refuted by a frozen witness. `GAPS.md` §3 has the full resolution record.

### 7.2 `scope:canonical-suffices`

Many cell kills are established for first-occurrence canonical objects only, usually via
`lemma:H2-prime`, whose established safe form is canonical-only. The bridge to an all-object bound:
any covering string of length `L` with `a(6) >= L` is shortest, hence canonical after trimming by
`lemma:pro-L1`; its canonical parse lands in some cell of the level by confinement plus
enumeration; if every cell at that level is dead for canonical objects, the contradiction follows.
The bridge is signed as mathematics by an adversarial audit, conditional on the prior all-object
rung and a semantically complete fixed-level partition. Its checker tests the structural bridge —
that every rung resting on a canonical-only kill carries this row in its dependency closure — not
the induction itself.

### 7.3 The block-packet theorem's general argument

`lemma:block-packet` (BP): the sum over good components of `t_H` is at most `4(1 + h + eta)`. Its
sharpness witness is two-implementation and independently replayed, at exact equality with 1,440
labelled sharp witnesses; its own three-step argument is prose with one implementation. BP forces
`J_good = 0` where `pro-reset` alone would not, and four cells rest on it. Its re-derivation from
the finite premise inventory is part of the same pending round as §7.1.

### 7.4 The premises of the refinement pipeline

`thm:refinement-zero-soundness` is proved but conditional by construction: R0 completeness, R1
necessity, R2 lift completeness, completion soundness, the path-cover enumerator, port extraction,
chronological skip obligations, symmetry quotienting, and every implementation prune are separate
obligations the theorem does not discharge. `GAPS.md` states which are discharged and which are
open. Pruning correctness is deliberately not absorbed into the completeness theorem; it now has
its own program-point simulation theorem and a per-site certification programme whose verdicts
are ledger rows, with the obligation row open until every site completes.

### 7.5 The `A3` anomaly branch of `F2`

`src/verify_f2_proof.py` verifies the finite steps of the `A2` (`j = 0`) branch. Only the `(1,0)`
cell with `j = 1` needs the `A3` anomaly branch; that cell is dead on three independent engines
regardless, and the ledger records a later analytic closure of the branch
(`ledger/lemmas.json`, the anomaly-branch row) that the paper's Appendix C.2 caveat predates —
the two are being synchronized. The limitation, while it stood, affected only the
**search-free** route to `a(6) >= 869`, which covers `j = 0` alone.

### 7.6 Evidence, as distinct from mathematics

The result's effective tier — the weakest link over its whole dependency closure — is stated and
kept current in `AUDIT.md`, which is generated from the ledger; `GAPS.md` states in prose what
holds the tier where it is. No copy of the tier distribution is quoted here, because a hardcoded
copy goes stale silently. The abstract reduction is complete; the end-to-end certification is
conditional on the obligations of §7 and `GAPS.md`.

---

## 8. What is not claimed

- **Not first to assert `a(6) = 872`.** Fritsch announced it in 2021 and has priority on the first
  located exact claim; gaps were identified in public discussion and no completed version is known.
  `LITERATURE.md` has the full analysis.
- **Not first to improve on 867.** Houston and Tadewaldt's `a(6) >= 868` predates this work.
- **Not the upper bound.** That is Houston's, 2014.
- **Not formally verified.** No part of this is machine-checked in Lean or Coq.
- **Not independently reimplemented end-to-end.** The coordinate system and the 209-cell partition
  have been recomputed clean-room from the definitions alone (2026-07-28), with exact agreement on
  every witness and every structural identity; the enumeration engines have no clean-room
  reimplementation.

What is claimed is the first complete, certificate-backed proof of the lower bound `a(6) >= 872`,
and hence the first complete determination of `a(6)`, offered as a provisional research claim for
refutation.
