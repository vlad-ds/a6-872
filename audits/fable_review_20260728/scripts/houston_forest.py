import sys
from collections import defaultdict

s = open('/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/superperm_n6/data/houston_872_raw.txt').read().strip()
assert len(s) == 872, len(s)
n = 6
# collect permutation windows in order of first occurrence
seen = set()
path = []
for i in range(len(s)-n+1):
    w = s[i:i+n]
    if len(set(w)) == n and w not in seen:
        seen.add(w); path.append(w)
assert len(path) == 720, len(path)

def weight(a, b):
    for k in range(n-1, -1, -1):
        if a[n-k:] == b[:k]:
            return n - k
    return n

ws = [weight(path[i], path[i+1]) for i in range(719)]
print("total weight:", sum(ws), "length check:", 6+sum(ws))
print("weight histogram:", {w: ws.count(w) for w in sorted(set(ws))})

def canon_rot(w):
    return min(w[i:]+w[:i] for i in range(len(w)))

def rotclass(p):          # 1-cycle id
    return canon_rot(p)

def genLoop(p):           # marker = last symbol, class of first n-1
    return (p[-1], canon_rot(p[:-1]))

# arcs: maximal runs of weight-1 edges
arc_starts = [0] + [i+1 for i, w in enumerate(ws) if w >= 2]
R = len(arc_starts)
s_split = R - 120
arcs = []
for j, a in enumerate(arc_starts):
    end = arc_starts[j+1]-1 if j+1 < len(arc_starts) else 719
    arcs.append((a, end))

# D(P): bipartite edges (rotclass of arc, genLoop of arc start)
edges = []
for (a, e) in arcs:
    edges.append((('C', rotclass(path[a])), ('L',) + genLoop(path[a])))

# sanity: arc lies in one 1-cycle
for (a, e) in arcs:
    cls = {rotclass(path[i]) for i in range(a, e+1)}
    assert len(cls) == 1

loops = {ed[1] for ed in edges}
classes = {ed[0] for ed in edges}
v = len(loops)
print("R =", R, "s =", s_split, "v =", v, "classes covered:", len(classes))

# union-find on D vertices
parent = {}
def find(x):
    while parent.setdefault(x, x) != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb: parent[ra] = rb

distinct_edges = set(edges)
print("edges (arcs):", len(edges), "distinct (C,L) pairs:", len(distinct_edges))
for a, b in edges:
    union(a, b)
comps = defaultdict(lambda: [0, 0])   # comp -> [num loops, num classes]
for x in set(parent) | loops | classes:
    pass
allv = loops | classes
kappa = len({find(x) for x in allv})
loops_per_comp = defaultdict(int)
classes_per_comp = defaultdict(int)
arcs_per_comp = defaultdict(int)
for L in loops: loops_per_comp[find(L)] += 1
for C in classes: classes_per_comp[find(C)] += 1
for a, b in edges: arcs_per_comp[find(a)] += 1
beta = len(edges) - len(allv) + kappa
print("kappa =", kappa, "beta =", beta)
print("component (loops, classes, arcs):", sorted((loops_per_comp[c], classes_per_comp[c], arcs_per_comp[c]) for c in loops_per_comp), )

# blocks: maximal runs of arcs joined by weight-2 edges
B = 1
x = 0
block_sizes = []
cur = 1
for j in range(len(arcs)-1):
    w_between = ws[arcs[j][1]]  # edge leaving last vertex of arc j
    assert w_between >= 2
    if w_between == 2:
        cur += 1
    else:
        B += 1; x += w_between - 3
        block_sizes.append(cur); cur = 1
block_sizes.append(cur)
print("B =", B, "x =", x, "block sizes:", sorted(block_sizes))
# confinement check: block within one component
idx = 0
for bs in block_sizes:
    comp_ids = {find(edges[idx+k][0]) for k in range(bs)}
    assert len(comp_ids) == 1, comp_ids
    idx += bs
print("confinement holds on every block")
# stats e,l and identities
l = v - 24
e = (872 - 867) - l
print("l =", l, "e =", e, "B+x =", B+x, "v-s+e =", v - s_split + e, "kappa == v-s+beta:", kappa == v - s_split + beta)
