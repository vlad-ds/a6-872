"""Verify every finite identity underlying `pro-L3`.

    t_H = 1  and skip-free   ==>   interval macro A_q(z) with exit P^q(z),  q = Delta_H

Pro's sigma-bijectivity proof, and it is stronger than the archived statement:
it needs neither `beta_H = 0` nor any bound on local surplus.  Acyclicity enters
one step earlier, via `pro-L2`, to establish skip-freeness in the canonical
setting.  Hence `H2-prime = pro-L2 + pro-L3` -- H2' is not primitive.

The argument in one line: order each rotation class's selected generators
cyclically, giving a bijection `sigma` on `E_H`; a single block makes the arc
starts `x_1..x_m` list `E_H` exactly once, so the `y_i = sigma(x_i)` do too;
skip-freeness forces `x_{i+1} = h(y_i)`, giving the set identity

    h(E_H \\ {y_m}) = E_H \\ {x_1}

so at most one selected generator has an unselected h-successor.  Since h
preserves marked loops, summing the selected-to-unselected boundary count over
loops gives `sum_L b(L) <= 1`: every loop is full except at most one, and that
one's selected set is a single cyclic h-interval of gap size q = Delta_H.

This script checks the four finite facts the argument consumes.  The connecting
algebra is prose, short, and line-checkable; it is not checked here.
"""
import pathlib
import sys
from itertools import combinations, permutations

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from components import shift, tau2, unshift                    # noqa: E402

PERMS = [tuple(p) for p in permutations(range(1, 7))]
FAIL = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def h(p):
    return tau2(unshift(p))


def h_inv(p):
    for _ in range(4):          # h has order 5
        p = h(p)
    return p


def P(p):
    return (p[0], p[5], p[1], p[2], p[3], p[4])


def P_q(p, q):
    for _ in range(q):
        p = P(p)
    return p


def main():
    bad = sum(1 for p in PERMS
              if len({p, h(p), h(h(p)), h(h(h(p))), h(h(h(h(p))))}) != 5
              or h(h(h(h(h(p))))) != p)
    check(bad == 0, f"all 720 h-orbits have size exactly five ({bad} failures)")

    bad = sum(1 for z in PERMS if h_inv(tau2(z)) != shift(z))
    check(bad == 0, f"h^-1(tau2 z) = shift(z) on all 720 states ({bad} failures)")

    bad = n = 0
    for z in PERMS:
        for q in range(5):
            w = shift(z)
            for _ in range(q):
                w = h_inv(w)
            n += 1
            bad += unshift(w) != P_q(z, q)
    check(bad == 0 and n == 3600,
          f"shift^-1(h^-q(shift z)) = P^q(z) on all {n} (z,q) pairs ({bad} failures)")

    # b(L) = 0 iff the loop is full;  b(L) = 1 iff the selected set is one
    # cyclic interval.  This is what turns sum_L b(L) <= 1 into the classification.
    bad = 0
    for r in range(1, 6):
        for S in combinations(range(5), r):
            Ss = set(S)
            b = sum(1 for y in Ss if (y + 1) % 5 not in Ss)
            full = len(Ss) == 5
            interval = any(all((st + i) % 5 in Ss for i in range(len(Ss)))
                           for st in range(5))
            bad += (b == 0) != full
            bad += (b == 1) != (interval and not full)
    check(bad == 0,
          f"boundary count vs interval, all 31 nonempty subsets of a 5-cycle ({bad} violations)")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("every finite identity under pro-L3 verified")
    print("=> H2-prime = pro-L2 + pro-L3; the anomaly ledger's hidden edge is closed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
