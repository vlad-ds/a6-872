"""Independent re-derivation of the paper Section 6.4 / Appendix F classification
of the 209 cells, and cross-check against the ledger cells.json.

Everything here is re-implemented from the paper's stated formulas ONLY:
  - cell rule: 0<=j<=e, 0<=s<=5l, e+l=delta, delta=1..4
  - Delta = 5l - s, x = e - j, kappa = 24 - 4l + Delta (beta=0)
  - F1: Delta + delta >= 5           (Thm 6.1)
  - F2: 3*Delta + 4*delta + 5*j >= 20  (Thm 6.2, whole-cell death when < 20 at beta=0)
  - branch (a) = l=0 reset OR F1 fails OR F2 fails
  - branch (b) = Corollary 5.11: kappa > j + F_{1+x+2j}(Delta)  (beta=0 is binding
    since kappa(beta)=24-4l+Delta+beta increases in beta and cap is beta-free)
  - branch (c) = the rest
The M table is copied from the paper Appendix D / profile_table.py (trusted input
for branch (b) only).
"""
import json
from functools import lru_cache
from collections import Counter, defaultdict

M = {0: 4, 1: 4, 2: 7, 3: 7, 4: 10, 5: 10,
     6: 11, 7: 13, 8: 14, 9: 15, 10: 16, 11: 17, 12: 19, 13: 19,
     14: 22, 15: 22, 16: 22, 17: 24, 18: 24, 19: 25, 20: 25}

@lru_cache(maxsize=None)
def best_sum(r, budget):
    if r == 0:
        return 0
    return max(M[b] + best_sum(r - 1, budget - b) for b in range(0, budget + 1))

cells = []
for delta in range(1, 5):
    for l in range(delta + 1):
        e = delta - l
        for s in range(5 * l + 1):
            for j in range(e + 1):
                Delta = 5 * l - s
                cells.append(dict(delta=delta, e=e, l=l, s=s, j=j,
                                  x=e - j, Delta=Delta,
                                  kappa=24 - 4 * l + Delta))
per_delta = Counter(c["delta"] for c in cells)
print("cell counts:", dict(per_delta), "total", len(cells))
assert dict(per_delta) == {1: 8, 2: 26, 3: 60, 4: 115} and len(cells) == 209

def branch(c):
    if c["l"] == 0:
        return "a"
    if c["Delta"] + c["delta"] < 5:
        return "a"                       # F1
    if 3 * c["Delta"] + 4 * c["delta"] + 5 * c["j"] < 20:
        return "a"                       # F2 (beta=0 whole-cell death)
    cap = c["j"] + best_sum(1 + c["x"] + 2 * c["j"], c["Delta"])
    if c["kappa"] > cap:
        return "b"                       # Corollary 5.11
    return "c"

for c in cells:
    c["branch"] = branch(c)

# ---- level table (paper 6.4) ----
tab = defaultdict(Counter)
for c in cells:
    tab[c["delta"]][c["branch"]] += 1
print("\nlevel table (paper claims a/b/c: d1 8/0/0, d2 14/12/0, d3 19/33/8, d4 19/37/59):")
tot = Counter()
for d in range(1, 5):
    print(f"  delta={d}: cells={sum(tab[d].values()):3d}  a={tab[d]['a']:3d}  "
          f"b={tab[d]['b']:3d}  c={tab[d]['c']:3d}")
    tot += tab[d]
print(f"  total  : a={tot['a']} b={tot['b']} c={tot['c']}  (paper: 60/82/67)")

# ---- Appendix F per-(e,l) table ----
appF = {  # (delta,(e,l)): (cells, a, b, c)
 (1,(1,0)):(2,2,0,0), (1,(0,1)):(6,6,0,0),
 (2,(2,0)):(3,3,0,0), (2,(1,1)):(12,7,5,0), (2,(0,2)):(11,4,7,0),
 (3,(3,0)):(4,4,0,0), (3,(2,1)):(18,7,7,4), (3,(1,2)):(22,5,13,4), (3,(0,3)):(16,3,13,0),
 (4,(4,0)):(5,5,0,0), (4,(3,1)):(24,5,4,15), (4,(2,2)):(33,4,7,22),
 (4,(1,3)):(32,3,8,21), (4,(0,4)):(21,2,18,1),
}
print("\nAppendix F per-(e,l) comparison:")
ok = True
for (d, (e, l)), want in sorted(appF.items()):
    sub = [c for c in cells if c["delta"] == d and c["e"] == e and c["l"] == l]
    got = (len(sub), sum(c["branch"] == "a" for c in sub),
           sum(c["branch"] == "b" for c in sub), sum(c["branch"] == "c" for c in sub))
    flag = "ok " if got == want else "MISMATCH"
    if got != want: ok = False
    print(f"  d={d} ({e},{l}): got {got}  paper {want}   [{flag}]")
print("Appendix F table:", "REPRODUCED" if ok else "MISMATCH")

# ---- quoted identities ----
exact3 = sorted((c["e"], c["l"], c["s"], c["j"]) for c in cells
                if c["delta"] == 3 and c["branch"] == "c")
print("\ndelta=3 exact layer:", exact3)
print("  paper: (2,1) s=0,1,2,3 j=2 and (1,2) s=0,1,2,4 j=1")
exact4_04 = [(c["s"], c["Delta"]) for c in cells
             if c["delta"] == 4 and c["e"] == 0 and c["branch"] == "c"]
print("delta=4 (0,4) exact layer:", exact4_04, " paper: s=6 Delta=14")
prof4 = Counter((c["e"], c["l"]) for c in cells if c["delta"] == 4 and c["branch"] == "c")
print("delta=4 exact profile:", dict(prof4), " paper: (3,1)15 (2,2)22 (1,3)21 (0,4)1")

# ---- 6.3 corollary details at delta=2 ----
d2 = [c for c in cells if c["delta"] == 2]
l0k = [c for c in d2 if c["l"] == 0]
f1k = [c for c in d2 if c["l"] > 0 and c["Delta"] + 2 < 5]
f2k = [c for c in d2 if c["l"] > 0 and c["Delta"] + 2 >= 5
       and 3 * c["Delta"] + 8 + 5 * c["j"] < 20]
bk = [c for c in d2 if c["branch"] == "b"]
print(f"\ndelta=2: l0 kills {len(l0k)} (paper 3), F1 kills {len(f1k)} (paper 9), "
      f"F2 kills {len(f2k)} (paper 2), 5.11 kills {len(bk)} (paper 12)")
mb = [c["kappa"] - (c["j"] + best_sum(1 + c["x"] + 2 * c["j"], c["Delta"])) for c in bk]
print(f"  branch-b margins at delta=2: min {min(mb)} max {max(mb)} (paper: 9 to 15)")
d1 = [c for c in cells if c["delta"] == 1]
f2k1 = [c for c in d1 if 3*c["Delta"] + 4 + 5*c["j"] < 20]
print(f"delta=1: F2 alone kills {len(f2k1)} of 8 (paper: all eight)")

# ---- fiber claim 4.4: 149 survivors of linear filters, beta ranges ----
survA = [c for c in cells if c["branch"] != "a"]
print(f"\nsurvivors of branch (a): {len(survA)} (paper 4.4 says 149)")
bmax = Counter(min(c["j"], max(c["s"] - 1, 0)) for c in survA)
print("  beta_max distribution:", dict(sorted(bmax.items())),
      " paper: 105 force beta=0, 35 allow <=1, 9 allow <=2, none >=3")

# ---- ledger reconciliation ----
led = json.load(open("/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/"
                     "a6-872-proof/a6_872_proof_package/ledger/cells.json"))
tot = sum(r["count"] for r in led)
bd = Counter()
for r in led:
    for k, v in r.get("by_delta", {}).items():
        bd[int(k)] += v
print(f"\nledger: {len(led)} rows, total count {tot}, by_delta {dict(sorted(bd.items()))}")
assert all(sum(r.get("by_delta", {}).values()) == r["count"] for r in led), \
    "row count != sum of its by_delta"
print("  every row's count equals the sum of its by_delta entries: ok")
dead = [r for r in led if not r.get("dead")]
print("  rows not marked dead:", [r["id"] for r in dead] or "none")
