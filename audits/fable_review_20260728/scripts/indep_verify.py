#!/usr/bin/env python3
"""Independent clean-room verification of witnesses for the a(6)=872 package.

Written from the DEFINITIONS in CLAIM.md / math/MATH.md (marked loop =
(distinguished last symbol, rotation class of the rest); genLoop(sigma) =
(sigma[-1], rotclass(sigma[:-1])); arcs = maximal weight-1 runs; blocks =
maximal segments whose internal separators all have weight 2, split at
weight>=3 edges; D(P) = bipartite classes x entered loops, one edge per arc).
No package code is imported or reused.
"""
import hashlib, itertools, sys
from collections import defaultdict

ROOT = "/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/a6-872-proof/a6_872_proof_package"

def sha(b): return hashlib.sha256(b).hexdigest()

def rotclass(w):
    return min(w[i:] + w[:i] for i in range(len(w)))

def genLoop(sigma):
    # marked loop generated at sigma: (marker = last symbol, rotation class of first n-1)
    return (sigma[-1], rotclass(sigma[:-1]))

def analyze(word, n, name):
    alpha = "".join(str(i+1) for i in range(n))
    perms = set("".join(p) for p in itertools.permutations(alpha))
    nfact = len(perms)
    HPV = 867 if n == 6 else (152 if n == 5 else None)
    base_loops = {6: 24, 5: 6}[n]   # (n-2)!
    nclasses = {6: 120, 5: 24}[n]   # (n-1)!

    print(f"\n===== {name} (n={n}) =====")
    L = len(word)
    print(f"length = {L}")
    assert set(word) <= set(alpha), "foreign symbols!"

    # covering + path of first occurrences
    seen = {}
    path = []
    for i in range(L - n + 1):
        w = word[i:i+n]
        if w in perms:
            if w in seen:
                # revisit: for these witnesses each perm should occur exactly once
                print(f"  REVISIT of {w} at {i} (first {seen[w]})")
            else:
                seen[w] = i
                path.append((i, w))
    missing = perms - set(seen)
    print(f"distinct permutations covered: {len(seen)}/{nfact}; missing: {len(missing)}")
    assert not missing, "not a superpermutation"
    assert len(path) == nfact

    # edge weights
    wts = [path[k+1][0] - path[k][0] for k in range(len(path)-1)]
    assert all(1 <= w <= n for w in wts)
    assert n + sum(wts) == L, "length != n + sum of weights ONLY if wasteful"
    waste = sum(w-1 for w in wts)
    hist = defaultdict(int)
    for w in wts: hist[w] += 1
    print(f"weight histogram: {dict(sorted(hist.items()))}, waste = {waste}")

    verts = [p for _, p in path]

    # arcs: maximal runs of weight-1 edges; arc starts = index 0 and targets of w>=2
    arc_start_idx = [0] + [k+1 for k, w in enumerate(wts) if w >= 2]
    R = len(arc_start_idx)
    s = R - nclasses
    # verify each arc stays inside one rotation class
    arc_of_vertex = {}
    arcs = []  # (class, loop, block_id later)
    bounds = arc_start_idx + [len(verts)]
    for a in range(R):
        seg = verts[bounds[a]:bounds[a+1]]
        cls = {rotclass(x) for x in seg}
        assert len(cls) == 1, "arc crosses classes!"
        arcs.append((cls.pop(), genLoop(seg[0])))
    classes_used = {c for c, _ in arcs}
    assert len(classes_used) == nclasses
    entered = []
    for c, Lp in arcs:
        if Lp not in entered: entered.append(Lp)
    v = len(entered)
    l = v - base_loops
    print(f"arcs R = {R}, s = R - {nclasses} = {s}; entered loops v = {v}, l = v - {base_loops} = {l}")

    # per-edge defect: d(w=1)=0; d(w>=2) = (w-1) - dc - dv
    # dc: source vertex completed its rotation class at time of exit
    # dv: target (an arc start) generates a not-yet-entered loop
    cls_count = defaultdict(int)
    cls_of = [rotclass(x) for x in verts]
    complete_at = {}
    for k, x in enumerate(verts):
        c = cls_of[k]
        cls_count[c] += 1
        if cls_count[c] == n:
            complete_at[c] = k
    assert len(complete_at) == nclasses, "some class never completed"
    # r: classes other than final vertex's class must complete strictly before final vertex
    final_cls = cls_of[-1]
    r = sum(1 for c, k in complete_at.items() if c != final_cls and k >= len(verts)-1)
    print(f"r (residual classes) = {r}; final class completes at index {complete_at[final_cls]} (last index {len(verts)-1})")

    ent_running = {genLoop(verts[0])}
    e = 0
    defects = []
    ncomplete_exits = 0
    for k, w in enumerate(wts):
        if w == 1:
            defects.append(0); continue
        dc = 1 if complete_at[cls_of[k]] <= k else 0
        Lt = genLoop(verts[k+1])
        dv = 1 if Lt not in ent_running else 0
        ent_running.add(Lt)
        d = (w - 1) - dc - dv
        assert d >= 0, f"negative defect at edge {k}: w={w} dc={dc} dv={dv}"
        defects.append(d); e += d
        ncomplete_exits += dc
    print(f"e (total defect) = {e};  sum(dc)={ncomplete_exits}, len identity: "
          f"{HPV}+e+r+l = {HPV+e+r+l}  vs  L = {L}  -> {'OK' if HPV+e+r+l==L else 'MISMATCH'}")

    Delta = (n-1)*l - s
    print(f"Delta = {(n-1)}l - s = {Delta}")

    # blocks: split at weight >= 3 edges; x = sum(boundary weight - 3)
    bnd = [k for k, w in enumerate(wts) if w >= 3]
    B = len(bnd) + 1
    x = sum(wts[k] - 3 for k in bnd)
    print(f"blocks B = {B} (boundaries at weights {[wts[k] for k in bnd]}), x = {x}")

    # D(P): bipartite, one edge per arc (class, loop)
    pairs = [(('C', c), ('L', Lp)) for c, Lp in arcs]
    assert len(set(pairs)) == R, "multi-edge in D(P)!"
    parent = {}
    def find(a):
        while parent.setdefault(a, a) != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[ra] = rb
    for a, b in pairs: union(a, b)
    comps = defaultdict(lambda: [set(), set(), 0])  # classes, loops, edges
    for (tc, c), (tl, Lp) in pairs:
        root = find(('C', c))
        comps[root][0].add(c); comps[root][1].add(Lp); comps[root][2] += 1
    kappa = len(comps)
    EdgesD = R; VertsD = nclasses + v
    beta = EdgesD - VertsD + kappa
    j = B - (v - s)
    print(f"kappa = {kappa}, beta = |E|-|V|+kappa = {EdgesD}-{VertsD}+{kappa} = {beta}")
    print(f"identities: kappa == v-s+beta: {kappa == v-s+beta}; B >= kappa: {B >= kappa}; "
          f"B+x == v-s+e: {B+x == v-s+e}; j = B-(v-s) = {j}; 0<=j<=e: {0 <= j <= e}; x == e-j: {x == e-j}")
    profs = sorted(((len(cl), len(lo), ed, ed - len(cl)) for cl, lo, ed in comps.values()),
                   key=lambda t: -t[1])
    print("components (classes, loops, arcs, s_H):", profs)
    print("per-component (v_H, s_H, beta_H):",
          [(lo, ed - cl, ed - (cl + lo) + 1) for cl, lo, ed, _ in
           [(len(c), len(o), e2, None) for c, o, e2 in comps.values()]][:0] or
          sorted([(len(o), e2 - len(c), e2 - (len(c)+len(o)) + 1) for c, o, e2 in comps.values()], key=lambda t: -t[0]))

    # block confinement: every block's arcs in one component; arcs & loops per block
    blk_of_arc = []
    bset = set(bnd)
    blk = 0
    for a in range(R):
        # block of arc a: number of boundaries strictly before its start edge index
        start_vertex = bounds[a]
        blk = sum(1 for k in bnd if k < start_vertex)
        blk_of_arc.append(blk)
    blk_arcs = defaultdict(list)
    for a in range(R): blk_arcs[blk_of_arc[a]].append(a)
    ok_conf = True
    binfo = []
    for bidx in sorted(blk_arcs):
        aa = blk_arcs[bidx]
        roots = {find(('C', arcs[a][0])) for a in aa}
        loops_in = {arcs[a][1] for a in aa}
        if len(roots) != 1: ok_conf = False
        binfo.append((len(aa), len(loops_in)))
    print(f"block confinement (each block in one D-component): {ok_conf}")
    print(f"blocks (n_arcs, n_loops): {sorted(binfo, key=lambda t: -t[0])}")
    return dict(L=L, e=e, r=r, l=l, v=v, s=s, B=B, x=x, j=j, kappa=kappa, beta=beta,
                Delta=Delta, waste=waste)

# ---- global loop-structure sanity (n=6), from the definition alone ----
def loop_structure_check():
    alpha = "123456"
    perms = ["".join(p) for p in itertools.permutations(alpha)]
    loops = defaultdict(set)   # loop -> set of member perms  V(L)
    genof = defaultdict(set)   # loop -> generator perms
    for p in perms:
        # membership: erase marker symbol m -> rotclass of remaining 5 == K
        for pos in range(6):
            m = p[pos]
            rest = p[:pos] + p[pos+1:]
            loops[(m, rotclass(rest))].add(p)
        genof[genLoop(p)].add(p)
    print("\n===== loop structure (n=6, from definition) =====")
    print(f"number of marked loops: {len(loops)} (expect 144)")
    sizes = {len(v) for v in loops.values()}
    print(f"|V(L)| values: {sizes} (expect {{30}})")
    gcounts = {len(g) for g in genof.values()}
    print(f"generators per loop: {gcounts} (expect {{5}}), loops with generators: {len(genof)}")
    # generator classes distinct per loop; classes per loop; loops per class
    cls_per_loop = set()
    class_loops = defaultdict(set)
    simple = True
    for Lp, mem in loops.items():
        cls = defaultdict(int)
        for p in mem: cls[rotclass(p)] += 1
        cls_per_loop.add(len(cls))
        if any(c != 6 for c in cls.values()): simple = False
        for c in cls: class_loops[c].add(Lp)
        gcls = {rotclass(p) for p in genof[Lp]}
        if len(gcls) != 5: simple = False
    print(f"classes per loop: {cls_per_loop} (expect {{5}}); "
          f"loops per class: {set(len(v) for v in class_loops.values())} (expect {{6}}); "
          f"incidence simple & gens in distinct classes: {simple}")
    perloopmembership = defaultdict(int)
    for Lp, mem in loops.items():
        for p in mem: perloopmembership[p] += 1
    print(f"loops containing each perm: {set(perloopmembership.values())} (expect {{6}})")

def main():
    # hashes
    for fn, exp_file, exp_word in [
        ("houston_872.txt",
         "875b33ad5b2f68e451acbcf7b5e697a784ec8fd2cd39954cd64d1d6bdd6665f0",
         "05c6ee7c7a0075fff25a15a7a4ffd47f86cf7da9868dd53dff69ef7ed99a701b"),
        ("872_nonsaturated_counterexample.txt",
         "ab6a6a11bd9397401c6fb882ff81ce0d3aa3375e54102080809e6deb1ede26b9",
         "0beb1c3e927e6c7bb12844496c126928e4d0bb34109f3bf507fd0ccfe9fb20af")]:
        b = open(f"{ROOT}/witnesses/{fn}", "rb").read()
        word = b.decode().strip()
        print(f"{fn}: file sha {'OK' if sha(b)==exp_file else 'MISMATCH '+sha(b)}, "
              f"word sha {'OK' if sha(word.encode())==exp_word else 'MISMATCH '+sha(word.encode())}")

    raw = open(f"{ROOT}/data/houston_872_raw.txt", "rb").read()
    hou = open(f"{ROOT}/witnesses/houston_872.txt").read().strip()
    print(f"data/houston_872_raw.txt identical to witness word: {raw.decode()==hou} ({len(raw)} bytes)")

    loop_structure_check()

    analyze(hou, 6, "Houston 872")
    ns = open(f"{ROOT}/witnesses/872_nonsaturated_counterexample.txt").read().strip()
    analyze(ns, 6, "872 nonsaturated counterexample")
    w873 = open(f"{ROOT}/data/superperm_n6_873.txt").read().strip()
    analyze(w873, 6, "campaign 873")
    for line in open(f"{ROOT}/witnesses/n5_minimal_census.txt"):
        line = line.strip()
        if not line: continue
        label, word = line.split(":")
        res = analyze(word, 5, f"n5 {label}")
        print(f"  label says {label}; computed e={res['e']} v={res['v']} s={res['s']}")

if __name__ == "__main__":
    main()
