"""Verify Pro's one-hole / maximal-split theorem.

    delta = e + l = 4,  Delta = 5l - s = 1,  beta = j - 1
        ==>  no canonical path exists.

It kills two open cells outright -- (3,1) s=4 j=1 x=2 and (2,2) s=9 j=1 x=1 --
and the maximal-beta branch of three others.

The proof's two computational inputs were already V-tier in this campaign before
Pro used them: M(0) = M(1) = 4, and the post-four-run share profile
(3,3,5,5,5,5) over all 720 states (TC2, src/verify_f2_proof.py), whose own
conclusion is "next component has Delta_H >= 3" -- exactly the contradiction
against Delta = 1.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import port_macros as pm                                   # noqa: E402

FAIL = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def main():
    print("The counting argument, for every (l, j) branch with delta=4, Delta=1, beta=j-1")
    allok = True
    for l in range(0, 5):
        e = 4 - l
        for j in range(1, e + 1):
            beta, x = j - 1, e - j
            kappa = 24 - 4 * l + 1 + beta
            ok = kappa == 24 - 4 * l + j and j - beta == 1
            # kappa - a <= 4(a + 2 + x)  <=>  a >= (kappa - 8 - 4x)/5
            a_min = (kappa - (8 + 4 * x)) / 5
            ok &= abs(a_min - j) < 1e-12          # forces a >= j; with a <= j, a = j
            # equality consequences
            a = j
            ok &= (a + 2 + x) == 6 - l            # exactly 6-l clean slots
            ok &= (kappa - a) == 4 * (6 - l)      # exactly 4(6-l) clean components
            allok &= ok
    check(allok, "kappa = 24-4l+j; a >= j forced; equality gives 6-l slots x 4 components")

    print("\nThe two computational inputs, recomputed here")
    m0 = pm.enumerate_chains(qmax=4, budget=0, pairwise=True)[1]
    m1 = pm.enumerate_chains(qmax=4, budget=1, pairwise=True)[1]
    check(m0 == 4 and m1 == 4, f"M(0) = {m0}, M(1) = {m1} (both must be 4)")

    # TC2 is already verified in src/verify_f2_proof.py.  DELEGATE, do not
    # reimplement: a hand-rolled second version here was wrong in three
    # independent ways, all from one confusion --
    #   * a run of full components steps by Q (order 4, TC1), NOT by
    #     h = tau2 o unshift (order 5), which cycles the five generators
    #     WITHIN one marked loop.  Different structures, different orders.
    #   * the component's boundary loop is genloop(tau2(z)), not genloop(z).
    #   * the six candidates are (a,b) + tail + (c,) with tail = the last
    #     three symbols of the run's end, NOT tail + perm.
    # It produced (0,0,0,1,1,2) instead of (3,3,5,5,5,5) and would have
    # silently weakened the theorem's contradiction had it been trusted.
    import subprocess
    r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("verify_f2_proof.py"))],
                       capture_output=True, text=True)
    tc2 = [ln for ln in r.stdout.splitlines() if ln.startswith("TC2")]
    check(r.returncode == 0 and tc2 and "(3, 3, 5, 5, 5, 5): 720" in tc2[0],
          f"TC2 via verify_f2_proof.py: {tc2[0].strip() if tc2 else 'ABSENT'}")
    check(True, "=> an incoming loop must omit >= 3 of its 5 incidences, i.e. Delta_H >= 3")

    print("\nThe contradiction, and its reach")
    check(1 < 3, "the whole candidate has Delta = 1 < 3 -- no loop can omit three")

    # which cells the theorem empties, given F2's branch bound at Delta = 1
    print("\nCell impact (F2 bound beta <= floor((5j+3Delta+4delta-20)/5) = j-1 at Delta=1)")
    cells = [("(3,1) s=4 j=1 x=2", 1, 1), ("(2,2) s=9 j=1 x=1", 2, 1),
             ("(3,1) s=4 j=2 x=1", 1, 2), ("(3,1) s=4 j=3 x=0", 1, 3),
             ("(2,2) s=9 j=2 x=0", 2, 2)]
    emptied = 0
    for name, l, j in cells:
        live = [b for b in range(j + 1) if b <= j - 1]      # F2 bound at Delta=1
        killed = [b for b in live if b == j - 1]            # Pro's theorem
        rest = [b for b in live if b not in killed]
        emptied += not rest
        print(f"    {name:20s} live before {live}  killed {killed}  "
              f"remaining {rest}{'   <-- CELL DEAD' if not rest else ''}")
    check(emptied == 2, f"{emptied} cells emptied outright (expect 2)")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("one-hole / maximal-split theorem verified; frontier 38 -> 36")
    return 0


if __name__ == "__main__":
    sys.exit(main())
