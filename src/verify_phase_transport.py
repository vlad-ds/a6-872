"""Why the Q-phase filter is dead: no P^q induces a map on Q-orbits.

A transfer T induces a well-defined map on Q-orbits iff T normalizes <Q>.  Q is a
4-cycle on positions 3456 fixing positions 1,2; P is a 5-cycle on positions 2..6.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from itertools import permutations
from components import P, Q

PERMS = list(permutations(range(1, 7)))
comp = lambda a, b: tuple(a[b[i] - 1] for i in range(6))
inv = lambda a: tuple(sorted(range(1, 7), key=lambda i: a[i - 1]))
qp, pp = Q((1, 2, 3, 4, 5, 6)), P((1, 2, 3, 4, 5, 6))

Qg = [(1, 2, 3, 4, 5, 6)]
while comp(Qg[-1], qp) != Qg[0]:
    Qg.append(comp(Qg[-1], qp))
assert len(Qg) == 4

N = [g for g in PERMS if sorted(comp(comp(g, x), inv(g)) for x in Qg) == sorted(Qg)]
assert len(N) == 16, len(N)                      # S_2 x D_8

Pq = (1, 2, 3, 4, 5, 6)
for q in range(1, 5):
    Pq = comp(Pq, pp)
    assert Pq not in N, f"P^{q} unexpectedly normalizes <Q>"

# the explicit failure: same input Q-orbit, different output Q-orbits
z = (1, 2, 3, 4, 5, 6)
a, b = P(P(z)), P(P(Q(z)))
assert (a[0], a[1]) != (b[0], b[1]), "counterexample does not separate orbits"
print(f"|<Q>|=4, |N_S6(<Q>)|={len(N)}, no P^q normalizes it; "
      f"P^2(123456)={''.join(map(str,a))} vs P^2(Q 123456)={''.join(map(str,b))} "
      f"-> different Q-orbits.  Phase transport is impossible.")
