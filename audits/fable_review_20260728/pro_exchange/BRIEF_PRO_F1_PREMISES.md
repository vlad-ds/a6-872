# BRIEF — Pro: discharge the §9.4 contested status, and the prune-monotonicity schema

**2026-07-28.** The a(6) = 872 package is announced today as a preliminary claim. One contested
question and one open obligation now dominate the path to a referee-grade certificate, and both are
mathematics — your lane. Premises are enumerated below with their verified scopes, and you must not
assume anything beyond them without flagging it.

**You are deliberately a fresh thread.** The original derivations of the two lemmas in Task 1 were
written by an earlier thread of this project, and the open question is precisely whether those
derivations silently consume an unproved claim. Independence from the original prose is therefore
part of your value: build the proofs from the definitions and the premise inventory; consult the
old derivations only as reference, never as authority.

## Reference material (attached / provided alongside this brief)

1. `paper/a6_872.md` — the proof paper. **Read first**: §3 (covering design, coordinates, defect
   normal form), §4 (confinement, the 209 cells), §5 (the graded component-transfer system —
   components, break states, ports, transfer, masks; this is where `t_H`, `h`, `eta`, `g`, packets,
   and "reset-good" are defined), Appendix A (all notation), Appendix C (the current F1/F2
   derivations as shipped — the text under audit), §9.4 (the contested status, verbatim).
2. `math/MATH.md` §8.12 (the port lemmas L1–L3, `genLoop`, `shift`, and gap G1's exact statement)
   and the sections its index lists for `pro-reset` and `block-packet` (the original derivations —
   reference only, per the note above).
3. If any term remains undefined after those, name it in your reply and it will be resolved from
   the record rather than guessed at.

## Background, in four sentences

The paper's §9.4 records a dispute the project refused to resolve by convenience: whether the
derivations of `lemma:pro-reset` (F1: `Delta + delta >= 5`) and `lemma:block-packet`
(BP: `sum over good components of t_H <= 4(1 + h + eta)`) consume only *finite, exhaustively
verified* port facts, or also the **general multi-loop Q-chain relation** (gap G1) — which is proved
only for single-loop star components. An independent review today confirmed the question is
load-bearing: **eight cells at delta = 3, 4 have F1 as their only recorded closure**
((2,1,4,2), (2,1,5,2), (3,1,5,1), (3,1,5,2), (3,1,5,3), (2,2,10,1), (2,2,10,2), (1,3,15,1),
coordinates `(e, l, s, j)`), beyond the four packet cells already known to rest on BP. The same
review verified a new finite fact (P4 below) that was computed today but never used in a written
derivation. Your Task 1 is to settle the dispute by re-derivation; if you settle it in the
unfavourable direction, that is a finding, not a failure.

## The premise inventory — everything you may use

Each premise is finite and machine-verified at the stated scope. Cite premises by label at every
step that uses one.

- **(P1)** `Q(z) = z1 z2 z4 z5 z6 z3` satisfies `Q^4 = id` with exactly 180 orbits on the 720
  states, all of size 4. *(verified over all 720)*
- **(P2)** (L1) `genLoop(y)` and `genLoop(shift(y))` share exactly two rotation classes.
  *(all 720 y)*
- **(P3)** (L3) After a run of four full components, the six candidate incoming loops overlap the
  used classes in exactly the profile `(3,3,5,5,5,5)`. *(all 720 states)*
- **(P4)** **(NEW — the Task A audit, computed 2026-07-28.)** Over all 518,400 ordered cut-state
  pairs: restricted to exact-weight-3 good-to-good boundaries there are 4,320 pairs; exactly 720 of
  those have class-disjoint boundary-loop incidence; and **every one of the 720 has target exactly
  `Q(source)`, zero exceptions**. Scope: arbitrary multi-loop reset-good components — the L4
  universe. *(exhaustive)*
- **(P5)** (L2, triple level) Each oriented triple lies in exactly 6 marked loops (120 triples);
  the same-marker mate is the unique class-disjoint one among the six; every cross-marker pair
  shares at least one class. *(all 120 triples)*
- **(P6)** The established structural lemmas, at their recorded scopes: `pro-L1` (first-occurrence
  normal form for a shortest superpermutation); `pro-L2` (a same-block improper skip forces
  `beta_H >= 1`; one-block trees are skip-free); `pro-L3` (`t_H = 1` + skip-free ⇒ interval macro
  `A_q(z)` with exit `P^q(z)`, needing neither `beta_H = 0` nor locality); `H2'` (first-occurrence
  canonical + `beta_H = 0` + `t_H = 1` ⇒ interval macro; **canonical-only**); the `M` table with
  `M(0) = 4`; confinement (`B >= kappa = v - s + beta`) and the coordinate identities.
- Elementary combinatorics and graph theory.

**Explicitly NOT available:** the general Q-chain relation for multi-loop full components (G1) —
"consecutive full components satisfy `z_{i+1} = Q(z_i)`" beyond what P4/P5 give you. That is the
contested unproved claim. Any step that needs it must be marked `[CONSUMES G1]` in red, not
silently absorbed.

**A warning from the terrain.** A frozen, independently reproduced witness exists of a full
multi-loop tree whose proper ribbon cycle, cut into two chronological blocks, has cut states in
**different `P`-orbits** (two loops sharing one rotation class, `beta = 0`, deficiency 0, zero
selected improper targets, proper 10-arc cycle split 6 + 4). An earlier draft in exactly this region
was retracted for linearizing the phase graph. Do not assume orbit-alignment properties that P4 does
not literally state.

## Task 1 — re-derive F1 and BP from the premise inventory

Produce line-checkable proofs of `lemma:pro-reset` (the general phase-packet inequality
`g <= 4(1 + h + eta)`, yielding F1) and `lemma:block-packet` (BP as stated above) in which **every
step cites its premises from P1–P6**. Three acceptable outcomes, in order of preference:

1. Complete derivations consuming only P1–P6 → the contested §9.4 status dissolves; state
   explicitly, per lemma, which premises carried the multi-loop cases (expected: P4 + P5 where the
   old prose gestured at "the full-loop port theorem").
2. Derivations that need one or more **new finite facts**: specify each precisely — universe,
   property, expected count if you can predict it — in a form an engineering thread can implement
   and run exhaustively. (This is how P4 came to exist; it is the preferred repair pattern.)
3. A proof that some step genuinely consumes G1 → mark it `[CONSUMES G1]`, state the minimal
   sub-claim of G1 actually needed, and stop there. This outcome re-opens the tier question and we
   need to know it today, not from a referee.

In all outcomes: list, for each of the eight F1-only cells above, whether your derivation covers it
at its coordinates (the l = 0 regime is already independently exhausted; the eight cells are the
ones that matter).

## Task 2 — the prune-monotonicity schema (obligation O6)

The package's Theorem 8.1 (soundness of a zero: initialization completeness + forward simulation +
acceptance completeness) deliberately does NOT absorb implementation prunes; each prune needs its
own proof that it cannot remove every witness of a survivor. There is no general theorem in the
package to instantiate. Produce one:

1. **A schema theorem**: precise sufficient conditions under which a prune
   `p : Records -> {keep, drop}` preserves the emptiness verdict — e.g. (i) *subsumption* prunes
   (for every dropped record there is a kept record whose continuation language contains the
   dropped one's — dominance must be proved against the FULL state the engine reads, cf. the dedup
   lesson), (ii) *invariant* prunes (dropped records violate a proved invariant of every member of
   `U(C)`), (iii) *bound* prunes (dropped records exceed a monotone resource bound proved for all
   completions). Prove the schema sound against Theorem 8.1's interface, and state exactly what
   must be checked per instance (the proof obligations, as a checklist).
2. **An instantiation template**: the fill-in form an engineering thread completes per production
   prune (prune site, category i/ii/iii, the dominance/invariant/bound claim, its proof or the
   finite check that establishes it). The engineering thread will extract the prune inventory from
   source and return it; round 2 pairs your schema with their inventory.

## Task 3 — stretch, only after 1 and 2: G1 proper

The Q-chain relation for multi-loop full components, full generality. No longer on the critical
path if Task 1 lands in outcome 1 or 2; a proof would still upgrade the search-free `a(6) >= 869`
route and permanently retire the sketch row. Attempt only with remaining budget.

## Format

Numbered claims; every step cites premises by label; every use of canonical-only lemmas (`H2'`)
flagged where scope matters; anything you believe is FALSE, say so plainly with a counterexample
sketch — this project has twice paid for checkers that asserted conclusions, and its most valued
contributions have been retractions and refutations (an earlier draft in exactly this region was
retracted for linearizing the phase graph, and that retraction is remembered as the correct
behaviour). If a statement in this brief contradicts something you can prove, the proof wins and we
want the correction.
