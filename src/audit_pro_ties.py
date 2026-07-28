"""Independent audit of Pro's six-tie certificates and revisit counterexample.

Shares only the DEFINITIONS (components.py primitives, which match Pro's exactly);
the certificate logic below is written from the statements, not from Pro's program.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from itertools import permutations
from collections import defaultdict
from components import rotclass, genloop, unshift, tau2, P, wt

PERMS = list(permutations(range(1, 7)))
h = lambda x: tau2(unshift(x))
W = lambda a, b: wt(6, a, b)

CLASSES = sorted({rotclass(p) for p in PERMS})
CID = {c: i for i, c in enumerate(CLASSES)}
LOOPGENS = defaultdict(list)
for p in PERMS:
    LOOPGENS[genloop(p)].append(p)
LOOPS = sorted(LOOPGENS)
LID = {L: i for i, L in enumerate(LOOPS)}
# full 5-class set of every marked loop (NOT just a macro's selected support)
LOOPFULL = [frozenset(CID[rotclass(g)] for g in LOOPGENS[L]) for L in LOOPS]
assert len(LOOPS) == 144 and all(len(s) == 5 for s in LOOPFULL)

def macro(z, q):
    x, sup = tau2(z), []
    for _ in range(5 - q):
        sup.append(CID[rotclass(x)]); x = h(x)
    ex = z
    for _ in range(q):
        ex = P(ex)
    return dict(z=z, q=q, start=tau2(z), exit=ex, I=z[2:5], O=ex[3:6],
                sup=frozenset(sup), loop=LID[genloop(tau2(z))])

MAC = [macro(z, q) for z in PERMS for q in range(5)]
BY_I = defaultdict(list)
for i, m in enumerate(MAC):
    BY_I[m["I"]].append(i)
ADJ = [BY_I[m["O"]] for m in MAC]

def parse(txt):                       # "123456/0 124563/0 ..." -> macro indices
    out = []
    for tok in txt.split():
        w, q = tok.split("/")
        out.append(PERMS.index(tuple(map(int, w))) * 5 + int(q))
    return out

A = parse("123456/0 124563/0 125634/0 126345/2 142635/0 146352/0 143526/2 124356/0 123564/0 125643/0")
B = parse("124365/0 123654/0 126543/0 125436/2 132546/0 135462/0 134625/2 123465/0 124653/0 126534/0")

def chain_ok(ch):
    return all(ch[i+1] in ADJ[ch[i]] for i in range(len(ch)-1))

print("=== residual pair, re-derived from our primitives ===")
for nm, ch in (("A", A), ("B", B)):
    sup = set().union(*(MAC[i]["sup"] for i in ch))
    print(f"  chain {nm}: {len(ch)} macros, budget {sum(MAC[i]['q'] for i in ch)}, "
          f"exact-port chain={chain_ok(ch)}, |support|={len(sup)}, "
          f"loops distinct={len({MAC[i]['loop'] for i in ch})}")
sA = set().union(*(MAC[i]["sup"] for i in A)); sB = set().union(*(MAC[i]["sup"] for i in B))
cov = sA | sB
loops20 = {MAC[i]["loop"] for i in A} | {MAC[i]["loop"] for i in B}
print(f"  supports disjoint: {not (sA & sB)}   |covered|={len(cov)}   loops={len(loops20)}")
print(f"  junction {''.join(map(str,MAC[A[-1]]['exit']))} -> "
      f"{''.join(map(str,MAC[B[0]]['start']))} weight={W(MAC[A[-1]]['exit'], MAC[B[0]]['start'])}")

CERT = ["123645","124536","134625","143526","152634","153642","162543","164532"]
cert = [CID[rotclass(tuple(map(int, w)))] for w in CERT]
print("\n=== eight-class covering certificate ===")
print(f"  distinct classes: {len(set(cert))}")
print(f"  all outside the covered supports: {all(c not in cov for c in cert)}")
bad = [(i, j) for a, i in enumerate(cert) for j in cert[a+1:]
       if any(i in L and j in L for L in LOOPFULL)]
print(f"  pairs co-occurring in some marked loop: {len(bad)} (need 0)")
# THE GAP PRO'S PROGRAM DOES NOT CHECK: are they outside the 20 ENTERED loops entirely?
inside = [c for c in cert if any(c in LOOPFULL[L] for L in loops20)]
print(f"  certificate classes lying inside an already-ENTERED boundary loop: "
      f"{len(inside)} {sorted(inside)}")
uncov = [c for c in range(120) if c not in cov]
uncov_inside = [c for c in uncov if any(c in LOOPFULL[L] for L in loops20)]
print(f"  uncovered classes: {len(uncov)}, of which inside an entered loop: {len(uncov_inside)}")

print("\n=== the counting argument redone on FULL loop class sets (MATH.md:1060) ===")
full20 = set().union(*(LOOPFULL[L] for L in loops20))
print(f"  union of the 20 boundary loops' FULL class sets: {len(full20)}")
outside = [c for c in range(120) if c not in full20]
print(f"  classes needing a NEW entered loop (mu(C)=0 so far): {len(outside)}")
# greedy lower bound on how many new loops those classes force
import itertools
def max_pairwise_free(cands):
    best = []
    def rec(pool, cur):
        nonlocal best
        if len(cur) + len(pool) <= len(best): return
        if not pool:
            if len(cur) > len(best): best = list(cur)
            return
        c = pool[0]
        rec([d for d in pool[1:] if not any(c in L and d in L for L in LOOPFULL)], cur+[c])
        rec(pool[1:], cur)
    rec(list(cands), [])
    return best
ind = max_pairwise_free(outside)
print(f"  largest pairwise-never-co-loop subset of those: {len(ind)}")
print(f"  loops available beyond the 20: v - kappa = 27 - 20 = 7")
print(f"  => forced new loops >= {len(ind)}; contradiction requires >= 8: "
      f"{'HOLDS' if len(ind) >= 8 else 'FAILS'}")

print("\n=== exact set cover: can <= 7 marked loops cover the 20 mu=0 classes? ===")
targets = frozenset(outside)
cand = sorted({frozenset(L & targets) for L in LOOPFULL if L & targets},
              key=lambda s: -len(s))
print(f"  candidate loops meeting them: {len(cand)}, max hit size {len(cand[0])}")
best = [None]
def cover(rem, used, limit):
    if not rem:
        best[0] = min(best[0], used) if best[0] else used; return True
    if used >= limit: return False
    c = min(rem)                                  # branch on a fixed uncovered element
    for s in cand:
        if c in s and cover(rem - s, used + 1, limit):
            return True
    return False
for k in range(1, 9):
    if cover(targets, 0, k):
        print(f"  MINIMUM loops needed = {k}   (available: 7)")
        print(f"  => Pro's contradiction {'HOLDS' if k > 7 else 'FAILS -- residual SURVIVES'}")
        break
else:
    print("  needs > 8 loops; contradiction holds")

# --- assertions, so `ledger.py check` actually checks something -------------
assert chain_ok(A) and chain_ok(B),            "residual chains are not exact-port chains"
assert not (sA & sB) and len(cov) == 92,       "support disjointness / 92 classes"
assert len(loops20) == 20,                     "20 distinct boundary loops"
assert W(MAC[A[-1]]["exit"], MAC[B[0]]["start"]) == 4, "junction weight 4"
assert len(set(cert)) == 8 and not bad,        "certificate: 8 classes, pairwise non-co-loop"
# the refutation itself
assert len(inside) == 4,   "4 certificate classes lie inside already-entered loops"
assert len(full20) == 100, "the 20 boundary loops' full class sets cover 100"
assert len(outside) == 20, "only 20 classes truly have mu(C)=0"
assert len(ind) == 4,      "largest pairwise-non-co-loop subset of those is 4, not 8"
print("\nall assertions passed")

print("\n=== REPAIR ATTEMPT: MATH.md 8.18 extra-loop test applied to this residual ===")
print(f"  hidden classes = 4*(v-kappa) = 4*7 = 28   vs  120-|supports| = {120-len(cov)}")
from collections import Counter
prof = Counter((len(L - cov), len(L & cov)) for L in LOOPFULL)
print("  loop profile (classes outside supports, classes inside):")
for k in sorted(prof): print(f"    {k}: {prof[k]}")
print(f"\n  loops with profile (4,1): {prof[(4,1)]}")
print("  8.18 argument: an extra loop hangs off the tree by exactly one parent class in a")
print("  support and can have no second support class (beta=0 forbids the cycle), so it must")
print("  have profile (4,1).")
print(f"  => {'CELL DIES -- Pro conclusion survives by the correct argument' if prof[(4,1)]==0 else 'test does NOT close it: (4,1) loops exist'}")

print("\n=== the constraint the 8.18 test actually imposes here ===")
comp = frozenset(range(120)) - cov
roots = [i for i, L in enumerate(LOOPFULL) if len(L - cov) == 4 and len(L & cov) == 1]
deep  = [i for i, L in enumerate(LOOPFULL) if len(L - cov) == 5]
print(f"  hidden classes to cover: {len(comp)};  extra loops available: 7")
print(f"  possible SUBTREE ROOTS  (profile (4,1)): {len(roots)}")
print(f"  possible DEEPER loops   (profile (5,0)): {len(deep)}   "
      f"(a (5,0) loop touches no support, so it cannot root a subtree)")
best = [0]
cands = roots + deep
def search(i, chosen, nroot, covered):
    if len(chosen) == 7 or i == len(cands):
        best[0] = max(best[0], len(covered)); return
    if len(covered) + 5 * (7 - len(chosen)) <= best[0]: return
    L = cands[i]
    if not (i < len(roots) and nroot >= 4):
        search(i + 1, chosen + [L], nroot + (i < len(roots)),
               covered | (LOOPFULL[L] - cov))
    search(i + 1, chosen, nroot, covered)
search(0, [], 0, frozenset())
print(f"\n  max hidden classes coverable by 7 admissible extra loops: {best[0]} of {len(comp)}")
print(f"  => {'CELL DIES: coverage is impossible' if best[0] < len(comp) else 'coverage possible; cell still open'}")
assert prof[(4,1)] == 4 and len(deep) == 8, "loop profile distribution"
assert best[0] == 23 < len(comp), "8.18 repair must kill the residual with margin"
print("\nrepair assertions passed")
