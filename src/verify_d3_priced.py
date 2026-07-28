"""Replay of `cellclass:d3-priced`: the 17 delta = 3 cells that die at PARANOID
`c = 2j` pricing of the safe anomaly ledger.

The ledger row carried the note "Die even at paranoid c=2j pricing. Reproduced by us."
with no checker, so the count 17 and -- more importantly -- the IDENTITY of the 17 had
never been re-derived here.  This file derives both from scratch.

WHAT THE ROW ACTUALLY CLAIMS

`lemma:anomaly-ledger` (V-orch) gives, for a canonical first-occurrence route,

        kappa  <=  j  +  F_{1 + c + x}(Delta),
        F_r(B) =  max { sum_i M(B_i) : sum_i B_i <= B, r parts },

where `c` is the number of route cuts charged per anomalous component.  MATH.md 8.28.1
records a canonical revisit counterexample that invalidates `c = j` outside the
`eta_rev = 0` sector, so the pricing the ledger is entitled to is the PARANOID one,
`c = 2j`.  This file therefore checks the `c = 2j` row, not the (much stronger, and
compromised) `c = j` row -- although it reports the latter too, since MATH.md 8.27.1
quotes it.

INDEPENDENCE.  `M(B)` is re-derived here by unpruned enumeration of exact interval-macro
chains (src/d3_cert_lib.m_table), not read from the hard-coded `profile_table.M`.  The
cell enumeration and the two structural filters F1/F2 are re-implemented from their
statements in MATH.md 8.22.4 / 8.23 and then cross-checked against
`profile_table.confinement_cells` / `surviving_cells`, so a drift in either shows up.

THE LOAD-BEARING OUTPUT is not the number 17 but the SET: the six delta = 3 cells that
survive paranoid pricing must be exactly the six carried by the other three ledger rows
(`cellclass:d3-l1` 2, `cellclass:d3-l2` 3, `cellclass:d3-s1-dead` 1).  If they were not,
the delta = 3 column would have a hole.

Run:  python src/verify_d3_priced.py
"""

from __future__ import annotations

import json
import pathlib
import sys
from math import factorial

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import d3_cert_lib as L                                            # noqa: E402

def _ledger_cells() -> list:
    """cells.json, from either repo layout.

    The campaign repo keeps the ledger at data/ledger/; the publication package
    keeps it at ledger/.  Looking in both means this file runs unmodified in
    either -- the portability defect we keep finding in other people's releases
    should not be one we ship.
    """
    import json
    for cand in (ROOT.parent / "data" / "ledger" / "cells.json",
                 ROOT.parent / "ledger" / "cells.json"):
        if cand.exists():
            return json.loads(cand.read_text())
    raise SystemExit("cells.json not found under data/ledger/ or ledger/")


FAIL = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


# --------------------------------------------------------------------------- #
# the cell enumeration and the two unconditional filters, from their statements
# --------------------------------------------------------------------------- #

def cells(delta, n=6):
    """MATH.md 8.22.4.  With beta = 0, B >= kappa = v - s and B + x = v - s + e, so
    B = v - s + j and x = e - j for j = 0..e."""
    out = []
    for l in range(delta + 1):
        e = delta - l
        v = factorial(n - 2) + l
        for s in range(5 * l + 1):
            Delta = 5 * l - s
            for j in range(e + 1):
                out.append(dict(e=e, l=l, s=s, j=j, x=e - j, Delta=Delta,
                                v=v, B=v - s + j, kappa=v - s))
    return out


def F1(Delta, delta, n=6):
    return Delta + delta >= factorial(n - 3) - 1


def F2(Delta, delta, j, n=6, beta=0):
    return ((n - 3) * Delta + (n - 2) * delta + (n - 1) * (j - beta)
            >= factorial(n - 2) - (n - 2))


def main():
    delta = 3
    print("Re-deriving M(B) by unpruned chain enumeration (no table consulted)")
    M = L.m_table(9)
    print("  " + "  ".join(f"M({b})={M[b]}" for b in sorted(M)))
    check(M == {0: 4, 1: 4, 2: 7, 3: 7, 4: 10, 5: 10, 6: 11, 7: 13, 8: 14, 9: 15},
          "re-derived M(0..9) equals the recorded table:M values")

    F = lambda r, B: L.best_sum(M, r, B)                            # noqa: E731
    check((F(4, 4), F(5, 1), F(3, 7), F(2, 9), F(3, 5)) == (22, 20, 21, 20, 18),
          f"F_4(4)={F(4,4)} F_5(1)={F(5,1)} F_3(7)={F(3,7)} F_2(9)={F(2,9)} "
          f"F_3(5)={F(3,5)} -- the five F-values the other two rows quote")

    print("\nThe delta = 3 cell column")
    allc = cells(delta)
    check(len(allc) == 60, f"{len(allc)} confinement cells at delta = 3 (expect 60)")
    l0 = [c for c in allc if c["l"] == 0]
    check(len(l0) == 4, f"{len(l0)} of them have l = 0 (cellclass:l0, dead by the "
                        f"reset theorem)")

    rest = [c for c in allc if c["l"] > 0]
    surv = [c for c in rest if F1(c["Delta"], delta) and F2(c["Delta"], delta, c["j"])]
    check(len(rest) - len(surv) == 15,
          f"F1 and F2 kill {len(rest) - len(surv)} of the remaining {len(rest)} "
          f"(cellclass:filters records 15)")

    # cross-check the enumeration and the filters against profile_table
    import profile_table as pt
    mine = {(c["e"], c["l"], c["s"], c["j"]) for c in allc}
    theirs = {(c["e"], c["l"], c["s"], c["j"])
              for c in pt.confinement_cells(delta, drop_l0=False)}
    check(mine == theirs, "cell enumeration agrees with profile_table.confinement_cells")
    mine_s = {(c["e"], c["l"], c["s"], c["j"]) for c in surv}
    theirs_s = {(c["e"], c["l"], c["s"], c["j"]) for c in pt.surviving_cells(delta)}
    check(mine_s == theirs_s, "F1/F2 survivors agree with profile_table.surviving_cells")

    out_of_scope = [c for c in surv if c["s"] == 0 or c["e"] == 0]
    open_cells = [c for c in surv if c["s"] > 0 and c["e"] > 0]
    check(len(out_of_scope) == 18,
          f"{len(out_of_scope)} survivors have s = 0 or e = 0 -- carried by "
          f"cellclass:s0-covered/s0-uncovered (6) and cellclass:e0-d34 (12)")
    check(sorted({(c["e"], c["l"]) for c in out_of_scope if c["s"] == 0}) ==
          [(0, 3), (1, 2), (2, 1)] and
          len([c for c in out_of_scope if c["s"] == 0]) == 6,
          "of those, 6 are the s = 0 cells and 12 the e = 0 (0,3) cells")
    check(len(open_cells) == 23,
          f"{len(open_cells)} cells reach the anomaly ledger (MATH.md 8.27 says 23)")

    print("\nParanoid pricing  kappa <= j + F_{1+2j+x}(Delta)")
    dead, alive = [], []
    for c in open_cells:
        cap = F(1 + 2 * c["j"] + c["x"], c["Delta"])
        (alive if c["kappa"] <= c["j"] + cap else dead).append(
            dict(c, cap=c["j"] + cap, margin=c["kappa"] - c["j"] - cap))
    check(len(dead) == 17,
          f"{len(dead)} of the 23 die at paranoid pricing (cellclass:d3-priced "
          f"records 17)")
    check(len(alive) == 6, f"{len(alive)} survive (MATH.md 8.27 table records 6)")

    print(f"    dead-cell margins kappa - cap: "
          f"min {min(d['margin'] for d in dead)}, "
          f"max {max(d['margin'] for d in dead)}")
    print("    the 17, as (e,l,s,j,x) with Delta, kappa, cap:")
    for d in sorted(dead, key=lambda d: (-d["e"], d["s"], d["j"])):
        print(f"      ({d['e']},{d['l']}) s={d['s']} j={d['j']} x={d['x']}   "
              f"Delta={d['Delta']:>2} kappa={d['kappa']:>2} cap={d['cap']:>2}"
              f"   margin {d['margin']}")

    survivors = sorted((c["e"], c["l"], c["s"], c["j"], c["x"]) for c in alive)
    print("\n    the 6 survivors, and the ledger rows that must own them:")
    for t in survivors:
        print(f"      (e,l)=({t[0]},{t[1]}) s={t[2]} j={t[3]} x={t[4]}")
    expected = [(1, 2, 1, 1, 0), (1, 2, 2, 1, 0), (1, 2, 4, 1, 0),
                (2, 1, 1, 2, 0), (2, 1, 2, 2, 0), (2, 1, 3, 2, 0)]
    check(survivors == expected,
          "the survivors are exactly (2,1) s=1,2,3 j=2 x=0 and (1,2) s=1,2,4 j=1 x=0")
    check(survivors[3:] == [(2, 1, 1, 2, 0), (2, 1, 2, 2, 0), (2, 1, 3, 2, 0)],
          "  (2,1) s=1 is cellclass:d3-s1-dead; s=2,3 are cellclass:d3-l1")
    check(survivors[:3] == [(1, 2, 1, 1, 0), (1, 2, 2, 1, 0), (1, 2, 4, 1, 0)],
          "  (1,2) s=1,2,4 are cellclass:d3-l2")

    print("\nThe compromised c = j row, for the record (MATH.md 8.27.1)")
    cj = [c["kappa"] - c["j"] - F(1 + c["j"] + c["x"], c["Delta"]) for c in open_cells]
    check(all(m > 0 for m in cj) and (min(cj), max(cj)) == (3, 8),
          f"at c = j every one of the 23 dies, margins {min(cj)}-{max(cj)} "
          f"(MATH.md 8.27.1 says 3-8) -- NOT used above, since the revisit "
          f"counterexample of 8.28.1 invalidates c = j")

    print("\nLedger closure at delta = 3")
    rows = _ledger_cells()
    by_delta = {}
    for r in rows:
        for k, v in (r.get("by_delta") or {}).items():
            by_delta[k] = by_delta.get(k, 0) + v
    check(by_delta.get("3") == 60,
          f"the ledger's delta = 3 rows account for {by_delta.get('3')} cells "
          f"(the enumeration has {len(allc)})")
    counts = {r["id"]: r.get("count") for r in rows}
    check(counts.get("cellclass:d3-priced") == len(dead),
          f"cellclass:d3-priced count {counts.get('cellclass:d3-priced')} "
          f"== the {len(dead)} cells re-derived here")
    check((counts.get("cellclass:d3-l1"), counts.get("cellclass:d3-l2"),
           counts.get("cellclass:d3-s1-dead")) == (2, 3, 1),
          "the six survivors are covered 2 + 3 + 1 by d3-l1, d3-l2, d3-s1-dead")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("cellclass:d3-priced replayed: 17 cells dead at paranoid c = 2j pricing,")
    print("and the 6 survivors are exactly the cells the other three rows own.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
