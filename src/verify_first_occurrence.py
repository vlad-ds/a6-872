"""Operational verification of lemma:pro-L1, the first-occurrence normal form.

The recorded proof sketch:

    List permutations by first-occurrence position t_1 < t_2 < ...;
    wt(pi_i, pi_{i+1}) <= t_{i+1} - t_i;                                (i)
    overlap-concatenation gives a covering string R with
    |R| = n + sum wt <= |S|;                                            (ii)
    at minimal |S|, termwise equality is forced;                        (iii)
    "hence every internal bridge permutation occurred earlier".         (iv)

(i) and (ii) are airtight and checked here on real witnesses.  (iii) is
checked as measurement.  (iv) is the step the sketch does NOT prove: it is
the OLD-WINDOW property (no NEW permutation window strictly inside a bridge),
which is what H2', pro-L2 and pro-L3 actually consume, and it requires an
extra argument (see the audit report: minimise the sum of first-occurrence
positions among minimal-length representatives; a premature new window lets
one re-normalise to a representative with strictly smaller sum, so the
minimiser has the property).  This script measures the premature-window
count and the idempotence of the normal form on every witness, so the gap's
empirical status is pinned even though its proof lives outside the sketch.

Checks (hard failures exit nonzero):
    1. every witness covers all n! permutations;
    2. inequality (i) holds at every consecutive pair;
    3. |R| = n + sum wt <= |S|, and R covers all n! permutations;
    4. re-normalising R reproduces R (idempotence) -- reported, and enforced
       for the minimal witnesses;
    5. premature-new-window count of R -- reported, enforced 0 for minimal
       witnesses (n=4 33, n=5 153s).

Witnesses: the known n=4 33; two n=5 153s from data/n5_minimal_census.txt;
Houston's 872 and our 873 (not known minimal: only (i)-(iv) reported).
"""
import itertools
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAIL = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def wt(p, q, n):
    """Minimal number of characters appended after window p to reach window q."""
    for w in range(1, n + 1):
        if p[w:] == q[:n - w]:
            return w
    return n


def first_occurrence_order(S, n):
    alphabet = set(S)
    first = {}
    for i in range(len(S) - n + 1):
        win = S[i:i + n]
        if len(set(win)) == n and set(win) <= alphabet and win not in first:
            first[win] = i + n          # end position, 1-indexed length consumed
    order = sorted(first, key=first.get)
    return order, first


def normalise(S, n):
    """The L1 overlap-concatenation.  Returns (R, order, weights, ineq_viol)."""
    order, first = first_occurrence_order(S, n)
    weights, viol = [], 0
    for a, b in zip(order, order[1:]):
        w = wt(a, b, n)
        weights.append(w)
        if w > first[b] - first[a]:
            viol += 1
    R = order[0] + "".join(b[n - w:] for b, w in zip(order[1:], weights))
    return R, order, weights, viol


def premature_count(R, n, order, weights):
    """New-permutation windows strictly inside bridges of R."""
    designated = {}
    pos = n
    designated[order[0]] = pos
    for b, w in zip(order[1:], weights):
        pos += w
        designated[b] = pos
    bad = 0
    for i in range(len(R) - n + 1):
        win = R[i:i + n]
        if len(set(win)) == n and win in designated and i + n < designated[win]:
            bad += 1
    return bad


def audit(name, S, n, minimal):
    nfact = 1
    for k in range(2, n + 1):
        nfact *= k
    order, first = first_occurrence_order(S, n)
    check(len(order) == nfact, f"{name}: covers all {nfact} permutations")
    R, order, weights, viol = normalise(S, n)
    check(viol == 0, f"{name}: inequality wt <= gap holds at all {len(weights)} pairs")
    check(len(R) == n + sum(weights), f"{name}: |R| = n + sum wt = {len(R)}")
    check(len(R) <= len(S), f"{name}: |R| = {len(R)} <= |S| = {len(S)}")
    ordR, _ = first_occurrence_order(R, n)
    check(len(ordR) == nfact, f"{name}: R covers all {nfact} permutations")
    eq = len(R) == len(S)
    print(f"         termwise equality (|R| = |S|): {eq}")
    # At termwise equality the bridge of R (the last wt chars of pi_{i+1}) is
    # exactly the segment S appended, so R must equal the trimmed S literally.
    # This is the step that makes the old-window property DEFINITIONAL: a new
    # permutation window strictly inside a first-occurrence gap would itself
    # be a first occurrence splitting the gap.
    trimmed = S[first_occurrence_order(S, n)[1][order[0]] - n:]
    trimmed = trimmed[:  # cut after the last first occurrence
        max(first_occurrence_order(S, n)[1].values()) -
        (first_occurrence_order(S, n)[1][order[0]] - n)]
    if eq:
        check(R == trimmed, f"{name}: at termwise equality R IS the trimmed S")
    pre = premature_count(R, n, order, weights)
    R2, _, _, _ = normalise(R, n)
    fixed = R2 == R
    print(f"         premature new windows in R: {pre};  normal form idempotent: {fixed}")
    if minimal:
        check(pre == 0, f"{name}: minimal witness has 0 premature new windows")
        check(fixed, f"{name}: minimal witness normal form is a fixed point")
    return R


def main():
    print("lemma:pro-L1 operational verification")
    n4 = "123412314231243121342132413214321"
    audit("n=4 minimal 33", n4, 4, minimal=True)

    lines = (ROOT / "data/n5_minimal_census.txt").read_text().splitlines()
    done = 0
    for ln in lines:
        if ":" not in ln:
            continue
        s = ln.split(":", 1)[1].strip()
        if len(s) == 153:
            done += 1
            audit(f"n=5 minimal 153 #{done}", s, 5, minimal=True)
        if done == 2:
            break
    check(done == 2, "two n=5 minimal witnesses loaded")

    houston = (ROOT / "data/houston_872_raw.txt").read_text().strip()
    check(len(houston) == 872, "Houston witness is 872 characters")
    audit("Houston 872", houston, 6, minimal=False)

    ours = (ROOT / "data/superperm_n6_873.txt").read_text().strip()
    check(len(ours) == 873, "our 873 witness is 873 characters")
    audit("our 873", ours, 6, minimal=False)

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("pro-L1 operational content verified on all witnesses")
    return 0


if __name__ == "__main__":
    sys.exit(main())
