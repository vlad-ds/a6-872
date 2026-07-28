"""Verify Pro's H,K,H,K crossing object: the j=2 kernel engines must support."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from collections import Counter
from components import rotclass, genloop, unshift, tau2, P, wt
h = lambda x: tau2(unshift(x))
BL = [("123456",0),("124563",0),("125634",4),("153426",0),("154263",4),
      ("146352",0),("143526",0),("145263",4),("156342",1),("126345",2)]
def mac(zs, q):
    z = tuple(map(int, zs)); x = tau2(z); sup, verts = [], []
    for _ in range(5 - q):
        sup.append(rotclass(x))
        verts += [tuple(x[k:] + x[:k]) for k in range(6)]
        x = h(x)
    e = z
    for _ in range(q): e = P(e)
    return dict(z=z, q=q, start=tau2(z), exit=e, sup=set(sup),
                loop=genloop(tau2(z)), verts=set(verts))
M = [mac(*b) for b in BL]
w = [wt(6, M[i]["exit"], M[i+1]["start"]) for i in range(len(M)-1)]
assert set(w) == {3} and len(w) == 9, w
lc = Counter(m["loop"] for m in M)
rep = sorted(k for k, v in lc.items() if v > 1)
assert len(lc) == 8 and len(rep) == 2
pos = {k: [i for i, m in enumerate(M) if m["loop"] == k] for k in rep}
word = "".join("H" if m["loop"] == rep[0] else "K" if m["loop"] == rep[1] else "."
               for m in M)
assert "".join(c for c in word if c != ".") == "HKHK", word
sup = [m["sup"] for m in M]
assert all(not (sup[i] & sup[j]) for i in range(10) for j in range(i+1, 10))
assert len(set().union(*(m["verts"] for m in M))) == 210
assert sum(m["q"] for m in M) == 15                      # Delta + 5*eta_rev = 5 + 10
# every loop carries marker 1 -> single fibre, as obs:fiber-confinement predicts
assert {m["loop"][0] for m in M} == {1}
print(f"HKHK verified: weights {set(w)}, word {word}, positions {list(pos.values())}, "
      f"210 vertices, budget 15, single-fibre (marker 1)")
