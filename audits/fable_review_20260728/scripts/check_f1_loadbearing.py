"""Which cells does F1 kill that F2 does not, and would Corollary 5.11 kill them anyway?
This measures the blast radius of the contested pro-reset/port-theorem step under F1."""
import functools
M = [4,4,7,7,10,10,11,13,14,15,16,17,19,19,22,22,22,24,24,25,25]

@functools.lru_cache(None)
def F(c, g):
    if c == 0: return 0
    best = -1
    for gp in range(0, min(g, 20) + 1):
        best = max(best, M[gp] + F(c - 1, g - gp))
    return best

only_f1 = []
for delta in range(1, 5):
    for l in range(0, delta + 1):
        e = delta - l
        for s in range(0, 5 * l + 1):
            for j in range(0, e + 1):
                Delta = 5 * l - s
                x = e - j
                f1 = Delta + delta < 5
                f2 = 3 * Delta + 4 * delta + 5 * j < 20
                if f1 and not f2:
                    # would 5.11 kill it? binding beta=0
                    kappa0 = 24 + l - s
                    killed_b = kappa0 > j + F(1 + x + 2 * j, Delta)
                    only_f1.append(((e, l, s, j), killed_b))

print("cells killed by F1 but NOT by F2:", len(only_f1))
for cell, kb in only_f1:
    print(" ", cell, "also killed by Cor 5.11:", kb)
print("all covered by (b):", all(kb for _, kb in only_f1))
