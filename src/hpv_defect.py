"""Independent re-implementation of the Raudvere HPV accounting, to stress-test
the crux lemma `defect_nonneg`.

The Lean proof of `a(6) >= 868` reduces, by telescoping (`defect_sum_pre`), to a
single LOCAL statement:

    for every edge i of a proper walk,   0 <= wt(v_i, v_{i+1}) - (dp_i + dc_i + dv_i)

Everything else in the 867 half of the argument is definitional algebra.  This
module reimplements the definitions from `Coeff2/Words.lean`, `Walks.lean` and
`Loops.lean` from scratch (no Lean, no shared code with our own search) and
checks the inequality on exhaustive small walks plus large random samples.

Definitions transcribed from the Lean source:
  wt n u v        = least d, 1<=d<=n, with u[d:] == v[:n-d]
  overlapWord u v = u ++ v[n-wt:]
  Improper u v    = exists 1<=h<wt with overlapWord[h:h+n] a permutation word
  ProperStep      = not Improper
  rotClass w      = canonical cyclic rotation of w
  genLoop s       = (s[-1], rotClass s[:-1])          -- marker is the LAST symbol
  activeLoop 0    = genLoop (vert 0)
  activeLoop(t+1) = genLoop (vert (t+1)) if wt(vert t, vert(t+1)) >= 2 else activeLoop t
  pStat W         = #distinct verts
  cStat W         = #rotation classes ALL of whose members lie in verts[:-1]
  vStat W         = #distinct activeLoop values over t < numVerts
  defect W i      = wt(v_i,v_{i+1}) - (dp_i + dc_i + dv_i)

Note the load-bearing positional convention in `Completed`: "strictly before the
final vertex", i.e. membership in `verts.dropLast`, not `verts`.

Run:  python src/hpv_defect.py [n] [samples]
"""

from __future__ import annotations

import random
import sys
from itertools import permutations


def make(n: int):
    perms = [tuple(p) for p in permutations(range(1, n + 1))]
    permset = set(perms)

    def wt(u, v):
        for d in range(1, n + 1):
            if u[d:] == v[: n - d]:
                return d
        return n

    def overlap_word(u, v):
        return u + v[n - wt(u, v):]

    def improper(u, v):
        ow = overlap_word(u, v)
        w = wt(u, v)
        for h in range(1, w):
            win = ow[h:h + n]
            if len(win) == n and win in permset:
                return True
        return False

    def proper(u, v):
        return not improper(u, v)

    def rotclass(w):
        if not w:
            return ()
        return min(tuple(w[i:] + w[:i]) for i in range(len(w)))

    def gen_loop(s):
        return (s[-1], rotclass(s[:-1]))

    return perms, permset, wt, proper, rotclass, gen_loop


class Accounting:
    """The p, c, v statistics and the per-edge defect, for one walk."""

    def __init__(self, n: int, tools):
        self.n = n
        self.perms, self.permset, self.wt, self.proper, self.rotclass, self.gen_loop = tools
        # all rotation classes of permutation words, with their full membership
        self.classes: dict[tuple, set] = {}
        for p in self.perms:
            self.classes.setdefault(self.rotclass(p), set()).add(p)

    def active_loops(self, verts):
        out = [self.gen_loop(verts[0])]
        for t in range(1, len(verts)):
            if self.wt(verts[t - 1], verts[t]) >= 2:
                out.append(self.gen_loop(verts[t]))
            else:
                out.append(out[-1])
        return out

    def p_stat(self, verts):
        return len(set(verts))

    def c_stat(self, verts):
        """#classes all of whose members occur in verts[:-1]  (dropLast!)."""
        seen = set(verts[:-1])
        return sum(1 for members in self.classes.values() if members <= seen)

    def v_stat(self, verts):
        return len(set(self.active_loops(verts)))

    def stats(self, verts):
        return self.p_stat(verts), self.c_stat(verts), self.v_stat(verts)

    def defects(self, verts):
        """The per-edge defects of the walk, plus the global monovariant slack."""
        out = []
        for i in range(len(verts) - 1):
            p0, c0, v0 = self.stats(verts[: i + 1])
            p1, c1, v1 = self.stats(verts[: i + 2])
            w = self.wt(verts[i], verts[i + 1])
            out.append(w - ((p1 - p0) + (c1 - c0) + (v1 - v0)))
        return out

    def monovariant_slack(self, verts):
        """wt(W) + 2 - (p + c + v);  the claim is that this is >= 0."""
        p, c, v = self.stats(verts)
        wtW = sum(self.wt(verts[i], verts[i + 1]) for i in range(len(verts) - 1))
        return wtW + 2 - (p + c + v)


def proper_successors(n, tools):
    perms, permset, wt, proper, rotclass, gen_loop = tools
    succ = {}
    for u in perms:
        succ[u] = [v for v in perms if v != u and proper(u, v)]
    return succ


def check_walk(acc: Accounting, verts, report):
    ds = acc.defects(verts)
    bad = [(i, d) for i, d in enumerate(ds) if d < 0]
    slack = acc.monovariant_slack(verts)
    if bad:
        report.setdefault("defect_violations", []).append((verts, bad))
    if slack < 0:
        report.setdefault("monovariant_violations", []).append((verts, slack))
    report["walks"] = report.get("walks", 0) + 1
    report["edges"] = report.get("edges", 0) + len(ds)
    return not bad and slack >= 0


def exhaustive(acc, succ, perms, depth, report):
    """Every proper walk of `depth` vertices, from every start."""
    def rec(path):
        if len(path) == depth:
            check_walk(acc, tuple(path), report)
            return
        for v in succ[path[-1]]:
            path.append(v)
            rec(path)
            path.pop()
    for s in perms:
        rec([s])


def random_walks(acc, succ, perms, count, length, rng, report):
    for _ in range(count):
        path = [rng.choice(perms)]
        for _ in range(length - 1):
            nxt = succ[path[-1]]
            if not nxt:
                break
            path.append(rng.choice(nxt))
        check_walk(acc, tuple(path), report)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    tools = make(n)
    perms = tools[0]
    acc = Accounting(n, tools)
    succ = proper_successors(n, tools)
    degs = {len(v) for v in succ.values()}
    print(f"n={n}: {len(perms)} permutations, proper out-degree {sorted(degs)}")

    report: dict = {}
    depth = 5 if n >= 5 else 6
    print(f"exhaustive over all proper walks of {depth} vertices ...", flush=True)
    exhaustive(acc, succ, perms, depth, report)
    print(f"  {report.get('walks', 0):,} walks, {report.get('edges', 0):,} edges")

    print(f"random proper walks: {samples} x length {4 * len(perms)} ...", flush=True)
    rng = random.Random(12345)
    random_walks(acc, succ, perms, samples, 4 * len(perms), rng, report)

    dv = report.get("defect_violations", [])
    mv = report.get("monovariant_violations", [])
    print()
    print(f"total: {report['walks']:,} walks, {report['edges']:,} edges checked")
    print(f"  defect < 0        : {len(dv)}")
    print(f"  monovariant < 0   : {len(mv)}")
    if dv:
        verts, bad = dv[0]
        print(f"  FIRST DEFECT VIOLATION: walk={verts} edges={bad}")
    if mv:
        print(f"  FIRST MONOVARIANT VIOLATION: {mv[0]}")
    if not dv and not mv:
        print("  => defect_nonneg and the HPV monovariant HELD on every case tested")
    return 1 if (dv or mv) else 0


if __name__ == "__main__":
    sys.exit(main())
