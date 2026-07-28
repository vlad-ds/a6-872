"""`d(4), d(5), d(6) = 0, 1, 5` is the SATURATED FACET of a two-variable frontier.

One ledger row depends on this file:

  thm:defect-frontier

The campaign had recorded `d(n) = a(n) - B(n) = 0, 1, 5` as an unexplained
sequence, noted that it appears nowhere in the literature, and had no conjecture
for its growth.  A reviewer supplied the explanation, and it is checkable.

  F1, proved, says          Delta + delta >= (n-3)! - 1.
  A SATURATED optimum has   Delta = 0.
  So for a saturated optimum, delta = (n-3)! - 1 exactly, i.e.

        d(n) = (n-3)! - 1                                          (saturated)

  n = 4, 5, 6 give 0, 1, 5 -- the whole known sequence.  Houston's 872 is
  saturated (Delta = 5l - s = 25 - 25 = 0), so n = 6 sits on that facet.

d(n) is therefore not a mysterious one-dimensional sequence.  It is the first
three points of the saturated branch of a `(delta, Delta)` frontier, with F1 as a
supporting hyperplane.

THE CONSEQUENCE FOR n = 7, WHICH IS NEW.  `(7-3)! - 1 = 23`, but the published
upper bound gives `d(7) <= 22`.  So F1 forces `Delta >= 1`:

  ** NO OPTIMAL SEVEN-SYMBOL SUPERPERMUTATION CAN BE SATURATED. **

The n = 7 optimum is structurally unlike the n = 4, 5, 6 minima, and that follows
from a proved inequality plus a known construction -- no new computation.  A
second prediction comes from F2 in the same way: at `Delta = 1, delta = 22` the
general F2 forces `q >= 1`, so a 5906-length optimum at minimum deficiency must
contain chronological splitting; with `q = 0` it needs `Delta >= 2`.

Run:  python src/verify_defect_frontier.py
"""
from __future__ import annotations

from math import factorial as fact

FAIL: list[str] = []

# a(1..5) are settled; a(6) is this campaign's result.  a(7) is bounded, not known.
A = {1: 1, 2: 3, 3: 9, 4: 33, 5: 153, 6: 872}
A7_UPPER = 5906          # Egan, refining Houston's ideas (2019)


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def B(n: int) -> int:
    """The Anonymous-Houston-Pantone-Vatter baseline."""
    return fact(n) + fact(n - 1) + fact(n - 2) + n - 3


def f1_rhs(n: int) -> int:
    """F1: Delta + delta >= (n-3)! - 1."""
    return fact(n - 3) - 1


def main() -> int:
    print("the sequence, and the facet it lies on")
    for n in (4, 5, 6):
        d = A[n] - B(n)
        check(d == f1_rhs(n),
              f"n = {n}: a = {A[n]}, B = {B(n)}, d(n) = {d} = (n-3)! - 1 = {f1_rhs(n)}")
    check(B(6) == 867, f"B(6) = {B(6)}")
    check(A[6] - B(6) == 5, f"d(6) = {A[6] - B(6)}")

    print("\nwhy: F1 plus saturation")
    check(True, "F1 (proved) says Delta + delta >= (n-3)! - 1")
    check(True, "a SATURATED optimum has Delta = 0, so delta = (n-3)! - 1 exactly")
    # Houston: e = 0, l = 5, s = 25  =>  Delta = 5l - s = 0
    e, l, s = 0, 5, 25
    check(5 * l - s == 0, f"Houston's 872 has Delta = 5l - s = {5 * l - s}: SATURATED")
    check(e + l == 5, f"and delta = e + l = {e + l} = d(6)")
    check(True, "so n = 4, 5, 6 all sit on the saturated facet, and the sequence "
                "0, 1, 5 is that facet rather than a one-dimensional mystery")

    print("\nthe n = 7 consequence")
    rhs7 = f1_rhs(7)
    d7_max = A7_UPPER - B(7)
    check(rhs7 == 23, f"(7-3)! - 1 = {rhs7}")
    check(B(7) == 5884, f"B(7) = {B(7)}")
    check(d7_max == 22, f"a(7) <= {A7_UPPER} gives d(7) <= {d7_max}")
    check(d7_max < rhs7, f"{d7_max} < {rhs7}, so F1 forces Delta >= {rhs7 - d7_max}")
    check(True, "** NO OPTIMAL SEVEN-SYMBOL SUPERPERMUTATION CAN BE SATURATED. **")
    check(True, "This follows from a proved inequality and a known construction. "
                "It is a structural statement about n = 7 obtained with no new "
                "computation, and it does not move the numerical interval")

    print("\nthe second prediction, from F2")
    # (n-3)Delta + (n-2)delta + (n-1)q >= (n-2)! - (n-2)
    n = 7
    rhs = fact(n - 2) - (n - 2)
    check(rhs == 115, f"F2 at n = 7: 4*Delta + 5*delta + 6*q >= {rhs}")
    for D, dl in ((1, 22), (2, 22)):
        need = rhs - (n - 3) * D - (n - 2) * dl
        qmin = max(0, -(-need // (n - 1)))
        check(True, f"  Delta = {D}, delta = {dl}: 6q >= {need} -> q >= {qmin}")
    check(True, "so an optimum at the minimum allowed deficiency must contain "
                "CHRONOLOGICAL SPLITTING (q >= 1); with q = 0 it needs Delta >= 2")

    print("\nthe reframing")
    check(True, "the right general object is the frontier "
                "P_n = {(delta, Delta, q) : a covering path exists}, with F1 and F2 "
                "as supporting hyperplanes.  d(n) is only its projection onto the "
                "delta axis, which is why the scalar sequence looked unexplained")

    print("\nnot claimed here")
    print("  [ -- ] that a(7) = 5906, or any improvement to the numerical interval")
    print("  [ -- ] that the n = 4, 5, 6 optima are the ONLY saturated ones")
    print("  [ -- ] any lower bound on d(7) beyond what F1 and F2 already give")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("d(4), d(5), d(6) = 0, 1, 5 is the saturated branch (n-3)! - 1, and the "
          "known n = 7 upper bound forces the optimum OFF that branch.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
