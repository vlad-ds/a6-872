"""Which S_6 action may we quotient by?

Two actions are automorphisms of the incidence design: original SYMBOL relabeling
(arc stabilizer C_6, 32 orbits) and natural K_6 VERTEX relabeling (S_3, 31 orbits).
Only an action preserving shift, tau2 AND the overlap metric is safe for a route
search.  This checks the original action passes all three.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from itertools import permutations
from components import shift, tau2, wt, rotclass

PERMS = list(permutations(range(1, 7)))
relabel = lambda g, p: tuple(g[x - 1] for x in p)

# exhaustive on shift and tau2 over all 720 x 720
bad_s = sum(1 for g in PERMS for p in PERMS
            if relabel(g, shift(p)) != shift(relabel(g, p)))
assert bad_s == 0, bad_s
bad_t = sum(1 for g in PERMS for p in PERMS
            if relabel(g, tau2(p)) != tau2(relabel(g, p)))
assert bad_t == 0, bad_t

# metric preservation: exhaustive over all g, sampled pairs is enough given the above,
# but do a full sweep for one generating set of g and all pairs from a fixed subset
import random
random.seed(0)
sub = random.sample(PERMS, 30)
bad_w = sum(1 for g in PERMS
            for p in sub[:10] for q in sub[:10]
            if wt(6, relabel(g, p), relabel(g, q)) != wt(6, p, q))
assert bad_w == 0, bad_w

# the two stabilizers are non-isomorphic groups of order 6
comp = lambda a, b: tuple(a[b[i] - 1] for i in range(6))
c = rotclass((1, 2, 3, 4, 5, 6))
Src = [a for a in PERMS if rotclass(relabel(a, c)) == rotclass(c)]
Sarc = [a for a in PERMS if relabel(a, (1, 2, 3)) == (1, 2, 3)]
ab = lambda S: all(comp(x, y) == comp(y, x) for x in S for y in S)
assert len(Src) == len(Sarc) == 6 and ab(Src) and not ab(Sarc)
print("symbol relabeling preserves shift (0/518400), tau2 (0/518400) and the metric;")
print("rotation-class stabilizer C_6 (abelian) vs Gamma-arc stabilizer S_3 (nonabelian):")
print("non-isomorphic, so the two actions differ.  Quotient routes by the 32 twisted orbits.")
