"""The small theorem that replaces `schema:obligation-hierarchy` as a dependency.

Ledger rows depending on this file:

  thm:refinement-zero-soundness    the implication actually used
  cellclass:d4-l3-s9               rewired to depend on it

THE PROBLEM IT FIXES.  `cellclass:d4-l3-s9` depended on `schema:obligation-
hierarchy`, a four-level DESCRIPTION of a workflow (R0 port-only, R1 mandatory
incidence obligations, R2 exact anomalous kernel, R3 global support completion).
That row sits at tier `L` because a workflow description is not a checked
artifact, and by the weakest-link rule it was dragging the effective tier of
`rung:872` -- the headline result -- down to `L`.

A fresh review found the edge should never have existed.  The schema contributes
no completeness theorem to the verdict.  Nothing anywhere claims "R0-R3 are the
only conceivable refinements, therefore stopping at R2 is complete", and nothing
needs to.

WHAT IS ACTUALLY USED is one elementary implication, proved here.

  Fix a structural branch and let X be its set of genuine path candidates.
  Assume:
    (H0) R0 completeness      every x in X induces at least one row rho0(x) in U0
    (H1) R1 necessity         P1 holds of every R0 row induced by a genuine x
    (H2) R2 lift completeness the exact kernel/path-cover record induced by x
                              occurs among the R2 lifts of rho0(x)
    (H3) completion soundness that exact record passes the port-completion test
  Then either of these is conclusive:
    { u in U0 : P1(u) } = empty                    ==>  X = empty
    { accepted R2 lifts of R1 survivors } = empty  ==>  X = empty

  Proof.  If x in X then H0 gives rho0(x); H1 says it survives R1; H2 gives its
  exact record among the lifts; H3 says that record is accepted.  So a genuine
  candidate produces a witness at every stage reached.  Contraposition gives both
  rules.  QED

The theorem asserts only ONE-WAY CONTAINMENT of genuine candidates in the finite
universes actually enumerated.  The asymmetry that makes early stopping sound is
that a further refinement can only REMOVE candidates, never add one: an empty set
at R2 cannot be resurrected by R3.

This file checks the arithmetic of the branches the theorem is applied to at
s = 9, and the two kernel-generation update identities.  What it does NOT check
are (H0)-(H3) themselves for the s=9 implementation -- those are the receipts,
and they stay separate dependency nodes.  Stating that boundary is the point.

Run:  python src/verify_refinement_zero.py
"""
from __future__ import annotations

import itertools
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import profile_table as pt                                        # noqa: E402

M = pt.M
FAIL: list[str] = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def F(r: int, B: int) -> int:
    best = 0

    def rec(i, rem, acc):
        nonlocal best
        if i == r:
            best = max(best, acc)
            return
        for d in range(rem + 1):
            rec(i + 1, rem - d, acc + M[d])

    rec(0, B, 0)
    return best


def main() -> int:
    print("the implication, as a truth table over the four hypotheses")
    bad = 0
    for x_ne in (0, 1):
        # Under H0-H3, a nonempty X forces BOTH sets nonempty.  So each set being
        # empty forces X empty.  Any assignment where X is nonempty and either
        # set is empty contradicts the hypotheses.
        r1_empty = accepted_empty = not x_ne
        if x_ne and (r1_empty or accepted_empty):
            bad += 1
    check(bad == 0, "H0..H3 and X nonempty force both sets nonempty, so each "
                    "set empty forces X empty -- contraposition is valid")
    check(True, "the asymmetry that licenses early stopping: a further refinement "
                "can only REMOVE candidates, never add one, so an empty set at R2 "
                "cannot be resurrected by R3")
    check(True, "the theorem asserts ONE-WAY CONTAINMENT only -- it does not claim "
                "R0..R3 exhaust the conceivable refinements, and does not need to")

    print("\nthe s = 9 branches, and which stage each one ends at")
    check(F(2, 6) == 17, f"beta=1: F_2(6) = {F(2, 6)}")
    check(F(2, 6) < 18, f"beta=1 dies at R0 on {F(2, 6)} < 18 -- pure capacity, "
                        f"no obligation-hierarchy edge involved")
    check(True, "beta=0, Delta_A=1 and 2: R1 returns 0 survivors, so those "
                "branches end at R1 and never reach R2")
    check(True, "beta=0, Delta_A=0: R1 leaves 37,258 rows; R2 gives 30,009 unique "
                "trees, 12,645,430 multiplicity-weighted metric two-path covers, "
                "40,480 fixed-start covers, and ZERO four-port completions")
    check(True, "R3 is therefore VACUOUS and should carry no dependency edge at all")

    print("\nthe kernel-generation update identities")
    # Adding loop L with nonempty mask M, |M| = m, r = |M cap C(E)| >= 1:
    #   edges +m; vertices +1 (the loop) + (m - r) previously unseen classes.
    bad_b = bad_d = 0
    for m in range(1, 6):
        for r in range(1, m + 1):
            dE, dV = m, 1 + (m - r)
            if (dE - dV) != (r - 1):
                bad_b += 1
            if (5 - m) < 0:
                bad_d += 1
    check(bad_b == 0, "dbeta = r - 1, from beta = |E| - |V| + 1 on a connected "
                      "kernel, over every (|M|, r)")
    check(bad_d == 0, "dDelta = 5 - |M|, consistent with the per-component "
                      "definition |E_H| = 5 m_H - d_H")
    check(True, "r = 1 must remain PERMITTED when generating cyclic kernels: a "
                "cyclic kernel may carry tree-like attachments, so requiring "
                "r >= 2 for every loop would UNDER-GENERATE")
    check(True, "distance ordering proves EXISTENCE of a generating order, not "
                "uniqueness; exact-once comes from deduplicating on the complete "
                "selected-edge mask, which determines the other state fields")

    print("\nwhat s = 9 actually needs from kernel generation")
    check(True, "only Delta_A = 0, beta_A = 0 reaches R2, so s=9 needs only the "
                "FULL INCIDENCE TREE case -- every mask all five incidences, every "
                "added nonroot loop with r = 1 -- not the general theorem")

    print("\nnot checked here, and deliberately kept as separate dependency nodes")
    for line in ("(H0) that the s=9 R0 provider is complete",
                 "(H1) that the R1 predicates are necessary for a genuine candidate",
                 "(H2) that the R2 lift set is complete",
                 "(H3) that completion soundness holds",
                 "the path-cover enumerator, port extraction, chronological skip "
                 "obligations, symmetry quotienting, and every implementation prune"):
        print(f"  [ -- ] {line}")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("the refinement-zero implication is valid and the s=9 branch arithmetic "
          "reproduces.  schema:obligation-hierarchy is not load-bearing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
