"""Verify Pro's explicit outer-twisted isomorphism, and reproduce the l=2 census.

Two claims, both previously tier L and both load-bearing: the Gamma identification
(under which the l=1 pentad theorem is proved) and the 14,400 mass-10 circulations
(which 18 of the open cells branch on).
"""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from itertools import permutations, combinations_with_replacement
from collections import defaultdict
from components import rotclass, genloop
from outer_k6 import LSETS

ROOT = pathlib.Path(__file__).resolve().parent.parent
ISO = ROOT / "pro/pipeline/superperm_certificate_pipeline/marked_loop_gamma_isomorphism.json"
if not ISO.exists():
    # Exit NONZERO, not 0.  This file used to print "skipping" and exit 0, which
    # made `ledger check` report measure:mass10-census and thm:outer-k6 as [ok]
    # on any machine without the data bundle -- two rows green on no evidence.
    # An absent input is a checker that did not run, never a checker that passed.
    print(f"BULK INPUT ABSENT, so nothing was verified: {ISO}\n"
          "  fetch the data bundle (archives/BULK_MANIFEST.json) and re-run.",
          file=sys.stderr)
    sys.exit(2)
d = json.load(open(ISO))

# --- 1. the isomorphism preserves incidence on all 720 flags -----------------
PERMS = list(permutations(range(1, 7)))
LG = defaultdict(list)
for p in PERMS:
    LG[genloop(p)].append(p)
loopstr = lambda L: f"{L[0]}:[{''.join(map(str,L[1]))}]"
LIDX = {loopstr(L): i for i, L in enumerate(sorted(LG))}
CIDX = {''.join(map(str, c)): i for i, c in enumerate(sorted({rotclass(p) for p in PERMS}))}
design = {LIDX[loopstr(L)]: frozenset(CIDX[''.join(map(str, rotclass(g)))] for g in LG[L])
          for L in sorted(LG)}
arcidx = {(tuple(a[0]), tuple(a[1])): i for i, a in enumerate(d['gamma_arcs'])}
gamma = {}
for i, cy in enumerate(d['gamma_5cycles']):
    v = [tuple(x) for x in cy]
    gamma[i] = frozenset(arcidx[(v[k], v[(k + 1) % 5])] for k in range(5))
pm, lm = d['point_map'], d['loop_map']
assert sorted(pm) == list(range(120)) and sorted(lm) == list(range(144))
assert all(frozenset(pm[c] for c in design[i]) == gamma[lm[i]] for i in range(144))
print("isomorphism: incidence preserved on 144/144 loops (720/720 flags), both maps bijections")

# --- 2. the l=2 census: 216,324 mass-10 circulations, 14,400 admissible ------
V = [(a, b) for a in range(1, 7) for b in range(1, 7) if a != b]
ADJ = {v: [(v[1], c) for c in range(1, 7) if c not in v] for v in V}
VI = {v: i for i, v in enumerate(V)}
def cycles(k):
    out = []
    for start in V:
        st = [(start, [start])]
        while st:
            cur, path = st.pop()
            if len(path) == k:
                if start in ADJ[cur]:
                    out.append(tuple(arcidx[(path[i], path[(i + 1) % k])] for i in range(k)))
                continue
            for nxt in ADJ[cur]:
                if nxt != start and nxt not in path and VI[nxt] >= VI[start]:
                    st.append((nxt, path + [nxt]))
    return out
C = {k: cycles(k) for k in (3, 4, 5, 6, 7, 10)}
assert [len(C[k]) for k in (3, 4, 5, 6, 7, 10)] == [40, 90, 144, 480, 1440, 34164]
def vec(*gs):
    v = [0] * 120
    for g in gs:
        for a in g: v[a] += 1
    return tuple(v)
circ = {vec(c) for c in C[10]}
circ |= {vec(a, b) for a in C[7] for b in C[3]}
circ |= {vec(a, b) for a in C[6] for b in C[4]}
circ |= {vec(a, b) for a, b in combinations_with_replacement(C[5], 2)}
circ |= {vec(a, b, c) for a in C[4] for b, c in combinations_with_replacement(C[3], 2)}
assert len(circ) == 216324, len(circ)
basis = {}
for s in LSETS:
    cur = sum(1 << c for c in s)
    while cur:
        p = cur.bit_length() - 1
        if p in basis: cur ^= basis[p]
        else: basis[p] = cur; break
def in_code(m):
    while m:
        p = m.bit_length() - 1
        if p not in basis: return False
        m ^= basis[p]
    return True
ok = sum(in_code(sum(1 << c for c in range(120) if v[pm[c]] & 1)) for v in circ)
assert ok == 14400, ok
assert max(max(v) for v in circ) == 3
print(f"l=2 census: {len(circ):,} mass-10 circulations, {ok:,} admissible after parity, "
      f"max multiplicity 3")
