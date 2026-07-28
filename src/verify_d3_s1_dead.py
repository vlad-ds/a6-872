"""Replay of `cellclass:d3-s1-dead`: the delta = 3 cell (e,l,s,j,x) = (2,1,1,2,0),
`Delta = 4`, `kappa = 24`, `B = 26`.  Recorded as METRIC-UNSAT, scope `all-objects`.

WHY NO CANONICALIZATION IS NEEDED (thm:s1-proper, V-orch)

At `s = 1` the total split surplus is 1, so exactly one rotation class carries two
selected cuts and every other carries one.  A genuine improper weight-2 transition needs
three distinct selected generators `x, y, shift(y)` in one class -- if `shift(y) = x` its
target is the already-visited source start -- so it needs surplus >= 2.  Hence every
weight-2 transition is proper, `beta = 0`, the incidence graph is a forest, and exactly
one component spans two marked loops while all others are single-loop stars.  Every
one-block component therefore has the exact interval-macro interface in the unrestricted
metric model.  This file checks the surplus/degree step directly (the 720x720 weight-2
successor scan, and the fact that our proper-only and metric kernel catalogues coincide)
rather than assuming it.

THE STRUCTURAL REDUCTION

`B = 26` blocks over `kappa = 24` components, each in at least one block, leaves exactly
two extra blocks: either ONE component in three blocks, or TWO components in two blocks
each.  Nothing else fits.

  * three blocks: deleting that component leaves 23 clean components in at most four
    exact chains, and `F_4(4) = 22 < 23`.  Dead by counting.
  * two anomalous components H and K, total deficiency `d_A`: 22 clean components in
    five chain slots with clean budget `4 - d_A`.  If `d_A >= 3` the clean budget is at
    most 1 and `F_5(1) = 20 < 22`.  So `d_A` is 0, 1 or 2, and the rest is finite.

THE FINITE SEARCH.  Over `d_A = 0,1,2`; every split of `d_A` between H and K; every
assignment of the single two-loop component (anomalous, or hidden among the clean macros
-- in which case it is relaxed to its boundary interval macro, which is sound because
relaxing only adds objects); all three reduced words HHKK, HKHK, HKKH; every five-slot
clean layout of total length 22 and total deficiency `4 - d_A`; every predecessor chain
`C0` porting into H's first block; the full relative orientation of K generated from its
first physical start; exact metric weight 3 at every boundary; and global class-mask and
boundary-loop disjointness throughout.

INDEPENDENCE.  All of it runs on src/d3_cert_lib, written from the statements against
src/components.py.  GPT-Pro's pipeline is neither imported nor read.  The two
instrumentation counters (C0 candidates, oriented second-kernel trials) are reproduced
as a bonus agreement check; the load-bearing output is the ZERO.

Run:  python src/verify_d3_s1_dead.py          (about 1-2 minutes)
"""

from __future__ import annotations

import pathlib
import sys
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import d3_cert_lib as L                                            # noqa: E402

FAIL = []
ID6 = L.ID6
PATTERNS = (("H", "H", "K", "K"), ("H", "K", "H", "K"), ("H", "K", "K", "H"))


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


# exact weight-3 neighbourhoods
W3_SUCC = {u: tuple(v for v in L.PERMS if L.W(u, v) == 3) for u in L.PERMS}
W3_PRED = {v: tuple(u for u in L.PERMS if L.W(u, v) == 3) for v in L.PERMS}
assert all(len(v) == 6 for v in W3_SUCC.values())
assert all(len(v) == 6 for v in W3_PRED.values())

EMPTY = L.chain_record(())
TEMPL: dict = {}
TCACHE: dict = {}


def templates(b, ln):
    if (b, ln) not in TEMPL:
        TEMPL[(b, ln)] = [()] if ln == 0 else L.chains_from_root(b, ln)
    return TEMPL[(b, ln)]


def oriented(b, ln, ti, alpha):
    key = (b, ln, ti, alpha)
    r = TCACHE.get(key)
    if r is None:
        r = L.chain_record(L.transform_chain(templates(b, ln)[ti], alpha))
        TCACHE[key] = r
    return r


def chains_after(spec, u):
    """Chains of shape `spec` whose start is at exact weight 3 from `u`."""
    b, ln = spec
    if ln == 0:
        return (EMPTY,)
    out = []
    for st in W3_SUCC[u]:
        for ti, c in enumerate(templates(b, ln)):
            out.append(oriented(b, ln, ti,
                                L.alpha_sending(L.MACROS[c[0]]["start"], st)))
    return out


def chains_before(spec, a):
    """Chains of shape `spec` whose exit is at exact weight 3 into `a`."""
    b, ln = spec
    if ln == 0:
        return (EMPTY,)
    out = []
    for ex in W3_PRED[a]:
        for ti, c in enumerate(templates(b, ln)):
            out.append(oriented(b, ln, ti,
                                L.alpha_sending(L.MACROS[c[-1]]["exit"], ex)))
    return out


def chains_between(spec, u, a):
    b, ln = spec
    if ln == 0:
        return (EMPTY,) if L.W(u, a) == 3 else ()
    return [r for r in chains_after(spec, u) if L.W(r["exit"], a) == 3]


def layouts(M, D, total=22, slots=5):
    """Five-slot clean layouts: deficiencies summing to D, lengths summing to 22.

    A slot is empty only at deficiency 0; otherwise a chain of that exact deficiency
    and exact length must exist.
    """
    poss = defaultdict(list)
    for b in range(D + 1):
        if b == 0:
            poss[b].append(0)
        for ln in range(1, M[b] + 1):
            if templates(b, ln):
                poss[b].append(ln)
    out = []

    def rec(i, rb, rl, acc):
        if i == slots:
            if rb == 0 and rl == 0:
                out.append(tuple(acc))
            return
        for b in range(rb + 1):
            for ln in poss[b]:
                if ln > rl:
                    continue
                rec(i + 1, rb - b, rl - ln, acc + [(b, ln)])

    rec(0, D, total, [])
    return out


def orient_kernel(rec, start, cache={}):
    key = (rec, start)
    r = cache.get(key)
    if r is None:
        r = L.transform_kernel(rec, L.alpha_sending(ID6, start))
        cache[key] = r
    return r


def search(M, kernels, stop_at_first=True):
    """The complete finite search.  Returns (stats, residuals)."""
    stats = Counter()
    residuals = []

    for dA in range(3):
        D = 4 - dA
        LS = layouts(M, D)
        stats[f"layouts_dA{dA}"] = len(LS)
        print(f"    d_A = {dA}: clean budget {D}, {len(LS)} five-slot layouts",
              flush=True)
        for dh in range(dA + 1):
            dk = dA - dh
            if dh > 2 or dk > 2:
                continue
            for kh, kk in (("S", "S"), ("T", "S"), ("S", "T")):
                for H in kernels[(kh, dh)]:
                    hp, hcm, hlm = H
                    for pattern in PATTERNS:
                        seq, occ = [], {"H": 0, "K": 0}
                        for c in pattern:
                            seq.append((c, occ[c]))
                            occ[c] += 1
                        for layout in LS:
                            for c0 in chains_before(layout[0], hp[0][0]):
                                if hcm & c0["union"] or hlm & c0["loopset"]:
                                    continue
                                stats["C0"] += 1
                                got = _walk(0, None, hcm | c0["union"],
                                            hlm | c0["loopset"], seq, hp, hcm, hlm,
                                            layout, kernels[(kk, dk)], stats,
                                            residuals, stop_at_first)
                                if got and stop_at_first:
                                    print("    *** RESIDUAL FOUND ***", flush=True)
                                    return stats, residuals
    return stats, residuals


def _walk(g, K, cm, lm, seq, hp, hcm, hlm, layout, kerK, stats, residuals, stop):
    c, i = seq[g]
    ports = hp if c == "H" else K[0]
    u = ports[i][1]
    if g == 3:
        for cr in chains_after(layout[4], u):
            if cm & cr["union"] or lm & cr["loopset"]:
                continue
            stats["residual"] += 1
            residuals.append((seq, layout))
            return True
        return False
    nc, ni = seq[g + 1]
    spec = layout[g + 1]
    if nc == "K" and K is None:
        if spec[1] == 0:
            for ast in W3_SUCC[u]:
                for K0 in kerK:
                    K1 = orient_kernel(K0, ast)
                    stats["Korient"] += 1
                    kp, kcm, klm = K1
                    if hcm & kcm or hlm & klm or cm & kcm or lm & klm:
                        continue
                    if _walk(g + 1, K1, cm | kcm, lm | klm, seq, hp, hcm, hlm,
                             layout, kerK, stats, residuals, stop) and stop:
                        return True
        else:
            for cr in chains_after(spec, u):
                if cm & cr["union"] or lm & cr["loopset"]:
                    continue
                cm1, lm1 = cm | cr["union"], lm | cr["loopset"]
                for ast in W3_SUCC[cr["exit"]]:
                    for K0 in kerK:
                        K1 = orient_kernel(K0, ast)
                        stats["Korient"] += 1
                        kp, kcm, klm = K1
                        if hcm & kcm or hlm & klm or cm1 & kcm or lm1 & klm:
                            continue
                        if _walk(g + 1, K1, cm1 | kcm, lm1 | klm, seq, hp, hcm, hlm,
                                 layout, kerK, stats, residuals, stop) and stop:
                            return True
        return False
    nports = hp if nc == "H" else K[0]
    target = nports[ni][0]
    for cr in chains_between(spec, u, target):
        if cm & cr["union"] or lm & cr["loopset"]:
            continue
        if _walk(g + 1, K, cm | cr["union"], lm | cr["loopset"], seq, hp, hcm, hlm,
                 layout, kerK, stats, residuals, stop) and stop:
            return True
    return False


def main():
    print("thm:s1-proper's finite content, checked directly")
    bad = sum(1 for u in L.PERMS
              if {v for v in L.PERMS if L.W(u, v) == 2} != {L.tau2(u), L.shift2(u)})
    check(bad == 0, "the weight-2 successors of every exit are exactly "
                    "{tau2(u), shift^2(u)} (720/720), so an improper step needs a "
                    "class with three selected cuts")

    print("\nThe counting reduction")
    M = L.m_table(4)
    print("  " + "  ".join(f"M({b})={M[b]}" for b in sorted(M)))
    F = lambda r, B: L.best_sum(M, r, B)                            # noqa: E731
    check(F(4, 4) == 22 and 22 < 23,
          f"F_4(4) = {F(4,4)} < 23: no component can occupy three blocks")
    check(F(5, 1) == 20 and 20 < 22,
          f"F_5(1) = {F(5,1)} < 22: d_A in {{0,1,2}}")
    check(26 - 24 == 2,
          "B - kappa = 26 - 24 = 2 extra blocks, so the only patterns are "
          "one component in 3 blocks or two components in 2 blocks each")

    print("\nNormalized two-block kernel catalogue (proper successors only)")
    kernels = {}
    for d in range(3):
        kernels[("S", d)] = L.singleton_kernels(2, d, proper_only=True)
        kernels[("T", d)] = L.two_loop_kernels(2, d, proper_only=True)
    sing = [len(kernels[("S", d)]) for d in range(3)]
    two = [len(kernels[("T", d)]) for d in range(3)]
    check(sing == [4, 6, 6], f"singleton-loop kernels by deficiency: {sing} "
                             f"(recorded 4 / 6 / 6)")
    check(two == [135, 224, 242], f"two-loop tree kernels by deficiency: {two} "
                                  f"(recorded 135 / 224 / 242)")

    # metric closure: allowing improper steps must not enlarge these catalogues,
    # which is what makes the all-objects scope tag safe without canonicalization
    msing = [len(L.singleton_kernels(2, d, proper_only=False)) for d in range(3)]
    mtwo = [len(L.two_loop_kernels(2, d, proper_only=False)) for d in range(3)]
    check(msing == sing and mtwo == two,
          f"allowing IMPROPER weight-2 steps gives the same catalogues "
          f"({msing}, {mtwo}) -- the certificate is metric, not canonical")

    print("\nThe complete finite search")
    stats, residuals = search(M, kernels, stop_at_first=True)
    lay = [stats[f"layouts_dA{d}"] for d in range(3)]
    check(lay == [1300, 125, 25], f"clean layouts by d_A: {lay} "
                                  f"(recorded 1300 / 125 / 25)")
    print(f"    C0 candidates                  {stats['C0']:>9,}")
    print(f"    oriented second-kernel trials  {stats['Korient']:>9,}")
    print(f"    complete residual routes       {len(residuals):>9,}")
    check(len(residuals) == 0,
          "ZERO complete residual routes -- the cell is METRIC-UNSAT")
    check(stats["C0"] == 176079,
          f"C0 candidates {stats['C0']:,} (recorded 176,079)")
    check(stats["Korient"] == 1147992,
          f"oriented second-kernel trials {stats['Korient']:,} "
          f"(recorded 1,147,992)")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("cellclass:d3-s1-dead replayed from our own primitives: (2,1) s=1 is")
    print("metric-UNSAT, with no canonicalization anywhere in the argument.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
