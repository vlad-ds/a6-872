"""The incidence graph D(P) and the topological decomposition e = beta + eta.

From the GPT-5.6-Pro consultation (2026-07-25).  For a covering simple path P,
decomposed into maximal weight-1 arcs:

  * left vertices  : the (n-1)! rotation classes (1-cycles)
  * right vertices : the v entered marked loops
  * edges          : one per maximal arc, joining the arc's rotation class C to
                     L = genLoop(first vertex of the arc)

At most one edge per pair (C,L), because a marked loop has a unique generator in
each rotation class it contains.  With kappa = #connected components,

    beta = |E| - |V| + kappa = R - ((n-1)! + v) + kappa = s - v + kappa,

where R = #arcs and s = R - (n-1)!.  The claim is

    e = beta + eta,   eta >= 0,   hence beta <= e,

so e = 0 forces D to be a FOREST with contiguous components joined only by
exact-weight-3 jumps.  This is NOT a per-edge additive statistic, so the
saturation theorem of MATH.md 8.9 does not apply to it -- which is the point.

Usage:  python src/incidence.py            # census over every witness we hold
"""

from __future__ import annotations

import pathlib
import sys
from math import factorial

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from superperm import string_to_path


def rotclass(t):
    return min(tuple(t[i:] + t[:i]) for i in range(len(t))) if t else ()


def genloop(s):
    return (s[-1], rotclass(s[:-1]))


def wt(n, a, b):
    for k in range(n - 1, 0, -1):
        if a[n - k:] == b[:k]:
            return n - k
    return n


def analyse(s: str, n: int) -> dict:
    """Full receipt: p, c, v, e, r, l, plus arcs, s, kappa, beta, eta, h-intervals."""
    verts = [tuple(int(ch) for ch in w) for w in string_to_path(s, n)]
    simple = len(verts) == len(set(verts))

    # --- arcs: maximal runs of weight-1 edges -------------------------------
    arcs = [[verts[0]]]
    for a, b in zip(verts, verts[1:]):
        if wt(n, a, b) == 1:
            arcs[-1].append(b)
        else:
            arcs.append([b])
    R = len(arcs)

    # --- the three statistics ----------------------------------------------
    p = len(set(verts))
    seen = set(verts[:-1])
    classes: dict = {}
    for x in verts:
        classes.setdefault(rotclass(x), set())
    allcls: dict = {}
    from itertools import permutations as P
    for x in P(range(1, n + 1)):
        allcls.setdefault(rotclass(x), set()).add(tuple(x))
    c = sum(1 for members in allcls.values() if members <= seen)

    active = [genloop(arcs[0][0])]
    for arc in arcs[1:]:
        active.append(genloop(arc[0]))
    v = len({genloop(a[0]) for a in arcs})

    wtW = sum(wt(n, verts[i], verts[i + 1]) for i in range(len(verts) - 1))
    e = wtW + 2 - (p + c + v)
    r = c - (factorial(n - 1) - 1)
    l = v - factorial(n - 2)

    # --- incidence graph D --------------------------------------------------
    edges = {(rotclass(a[0]), genloop(a[0])) for a in arcs}
    nodes = {("C", cl) for cl, _ in edges} | {("L", lp) for _, lp in edges}
    adj: dict = {u: set() for u in nodes}
    for cl, lp in edges:
        adj[("C", cl)].add(("L", lp))
        adj[("L", lp)].add(("C", cl))
    seenv, kappa, comp_sizes = set(), 0, []
    for u in nodes:
        if u in seenv:
            continue
        kappa += 1
        stack, size = [u], 0
        while stack:
            x = stack.pop()
            if x in seenv:
                continue
            seenv.add(x)
            size += 1
            stack.extend(adj[x] - seenv)
        comp_sizes.append(size)
    beta = len(edges) - len(nodes) + kappa
    eta = e - beta

    # --- h-interval fragmentation: sum over loops of (intervals - 1) --------
    def hmap(x):
        inv = x[-1:] + x[:-1]                       # shift^{-1}
        return inv[2:] + (inv[1], inv[0])           # tau2 . shift^{-1}
    starts_by_loop: dict = {}
    for a in arcs:
        starts_by_loop.setdefault(genloop(a[0]), set()).add(a[0])
    frag = 0
    for lp, used in starts_by_loop.items():
        # the loop's generators form one h-cycle; count cyclic intervals of `used`
        gen = None
        for x in used:
            gen = x
            break
        cyc, y = [], gen
        for _ in range(n - 1):
            cyc.append(y)
            y = hmap(y)
        if set(cyc) < used or not used <= set(cyc):
            frag += len(used) - 1          # fallback: cannot lay out; be conservative
            continue
        mask = [x in used for x in cyc]
        m = len(mask)
        if all(mask):
            iv = 1
        else:
            iv = sum(1 for i in range(m) if mask[i] and not mask[(i - 1) % m])
        frag += iv - 1

    return dict(simple=simple, length=len(s), p=p, c=c, v=v, wt=wtW,
                e=e, r=r, l=l, R=R, s=R - factorial(n - 1),
                kappa=kappa, beta=beta, eta=eta, frag=frag,
                comp_sizes=sorted(comp_sizes, reverse=True), edges=len(edges))


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    cases = [("n=4 minimal 33", 4, "123412314231243121342132413214321")]
    for line in (root / "runs" / "table_n5.txt").read_text().splitlines():
        f = line.split()
        if f and f[0] == "W" and f[2] == "29":
            cases.append(("n=5 minimal 153", 5, f[6]))
    for name, fn in (("n=6 Houston 872", "houston_872_raw.txt"),
                     ("n=6 our 873", "superperm_n6_873.txt")):
        f = root / "data" / fn
        if f.exists():
            cases.append((name, 6, f.read_text().strip()))

    print(f"{'case':<20} {'simple':>6} {'e':>3} {'r':>3} {'l':>3} "
          f"{'s':>3} {'kappa':>5} {'beta':>4} {'eta':>4} {'frag':>4}  beta<=e?")
    ok = True
    for name, n, s in cases:
        d = analyse(s, n)
        good = d["beta"] <= d["e"] and d["eta"] >= 0 and d["frag"] <= d["e"]
        ok &= good
        print(f"{name:<20} {str(d['simple']):>6} {d['e']:>3} {d['r']:>3} {d['l']:>3} "
              f"{d['s']:>3} {d['kappa']:>5} {d['beta']:>4} {d['eta']:>4} {d['frag']:>4}"
              f"  {'OK' if good else '*** FAIL ***'}")
        print(f"{'':<20} components (vertex counts): {d['comp_sizes']}")
    print()
    print("beta <= e and frag <= e on every witness:", ok)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
