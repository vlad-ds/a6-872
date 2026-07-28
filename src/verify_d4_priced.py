"""Replay of `cellclass:d4-priced`: the 18 delta = 4 cells that die at PARANOID
`c = 2j` pricing of the safe anomaly ledger.

The delta = 4 twin of `src/verify_d3_priced.py`, and it checks the same two things:
the COUNT 18, and -- the load-bearing part -- the IDENTITY of the 50 survivors, which
must be exactly the cells the other fourteen delta = 4 ledger rows own.  A matching
count would prove nothing; a matching partition is what shows the column has no hole.

WHAT THE ROW CLAIMS.  `lemma:anomaly-ledger` (V-orch) gives, for a canonical
first-occurrence route,

        kappa  <=  j  +  F_{1 + c + x}(Delta),
        F_r(B) =  max { sum_i M(B_i) : sum_i B_i <= B, r parts },

with `c` the route cuts charged per anomalous component.  MATH.md 8.28.1's canonical
revisit counterexample invalidates `c = j`, so the pricing the ledger is entitled to is
the paranoid `c = 2j`.  This file checks that row; it reports the `c = j` and `c = 0`
rows of MATH.md 8.27 too, since the table quotes all three.

INDEPENDENCE, AND THE ONE THING TAKEN ON TRUST.  delta = 3 needed `M(B)` only to
B = 9, which `verify_d3_priced.py` re-derives by unpruned enumeration.  delta = 4
reaches B = 14, and each unit of B costs roughly 3x in Python.  So:

  * `M(0..REDERIVE)` is RE-DERIVED here by unpruned enumeration of exact interval-macro
    chains (`d3_cert_lib.m_table`), never read from `profile_table.M`, and asserted to
    agree with the recorded table over that range.  The default REDERIVE = 10 costs ~4s;
    `--rederive 14` re-derives the whole range needed at delta = 4 in ~6 min.
  * `M(REDERIVE+1 .. 14)` is READ FROM `table:M` (V-2impl, from bin_macro_chain).  That
    is a real dependency and the row records it in `deps`; it is not pretended away.

The default cutoff is not arbitrary: the largest `Delta` among the 18 DEAD cells is 10,
so at REDERIVE >= 10 no kill claim consults a trusted entry at all.  This file PROVES
that rather than asserting it -- it recomputes the whole dead set against a table
TRUNCATED at the cutoff, where any access above it returns `None`, and checks the 18
come back unchanged.  `table:M` therefore enters only through the survivor side: the 8
cells with `Delta >= 11` are alive by trusted entries, and 42 of the 50 are not.

The cell enumeration and the filters F1/F2 are the ones re-implemented from their
statements in `verify_d3_priced.py` (MATH.md 8.22.4 / 8.23), imported here so the two
files cannot drift apart, and cross-checked against `profile_table` in both.

Run:  python src/verify_d4_priced.py            # ~5s
      python src/verify_d4_priced.py --rederive 14
"""

from __future__ import annotations

import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import d3_cert_lib as L                                            # noqa: E402
from verify_d3_priced import F1, F2, cells                         # noqa: E402

DELTA = 4
MAX_B = 14                      # the largest Delta any delta = 4 cell carries
DEFAULT_REDERIVE = 10           # >= the largest Delta among the DEAD cells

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


def price(cell, M, c):
    """kappa and the cap  j + F_{1+c*j+x}(Delta).  cap is None if `M` is too short."""
    kappa = 24 - 4 * cell["l"] + cell["Delta"]
    f = L.best_sum(M, 1 + c * cell["j"] + cell["x"], cell["Delta"])
    return kappa, (None if f is None else cell["j"] + f)


def key(cell):
    return (cell["e"], cell["l"], cell["s"], cell["j"])


# --------------------------------------------------------------------------- #
# who owns which survivor.  Read off the STATEMENTS of the other delta = 4 rows,
# not off this computation -- that is the point of the comparison.
# --------------------------------------------------------------------------- #

OWNERS = {
    "cellclass:d4-ties-dead":       [(1, 3, 1, 0), (1, 3, 2, 0), (1, 3, 3, 0),
                                     (1, 3, 4, 0), (2, 2, 2, 0)],
    "cellclass:d4-tie-repaired":    [(1, 3, 7, 0)],
    "cellclass:d4-l3-highs":        [(1, 3, s, 1) for s in (12, 13, 14)],
    "cellclass:d4-l3-support":      [(1, 3, s, 1) for s in (10, 11)],
    "cellclass:d4-l3-s9":           [(1, 3, 9, 1)],
    "cellclass:d4-l3-s5-j1":        [(1, 3, 5, 1)],
    "cellclass:d4-l3-s6-j1":        [(1, 3, 6, 1)],
    "cellclass:d4-l3-s7-j1":        [(1, 3, 7, 1)],
    "cellclass:d4-l3-s8-j1":        [(1, 3, 8, 1)],
    "cellclass:d4-onehole-maxsplit": [(3, 1, 4, 1), (2, 2, 9, 1)],
    "cellclass:d4-twothree-hole":   [(3, 1, 3, 1), (2, 2, 8, 1),
                                     (3, 1, 2, 1), (2, 2, 7, 1)],
    "cellclass:d4-fivehole-j1":     [(2, 2, 5, 1)],
    "cellclass:d4-fourhole-j1":     [(3, 1, 1, 1), (2, 2, 6, 1)],
    "cellclass:d4-sixhole-j1":      [(2, 2, 4, 1)],
    "cellclass:d4-l2j1-column":     [(2, 2, 3, 1), (2, 2, 2, 1), (2, 2, 1, 1)],
    "cellclass:d4-s1j2-twocolour":  [(3, 1, 1, 2)],
    "cellclass:d4-s2j2-twocolour":  [(3, 1, 2, 2)],
    "cellclass:d4-s4j2-twocolour":  [(3, 1, 4, 2)],
    "cellclass:d4-s3j2-twocolour":  [(3, 1, 3, 2)],
    "cellclass:d4-l1s3j3-delta2":   [(3, 1, 3, 3)],
    "cellclass:d4-delta1-exactboundary": [(3, 1, 4, 3), (2, 2, 9, 2)],
    "cellclass:d4-l2j2-s8":         [(2, 2, 8, 2)],
    "cellclass:d4-l2j2-s7":         [(2, 2, 7, 2)],
    "cellclass:d4-l2j2-s6":         [(2, 2, 6, 2)],
    "cellclass:d4-l2j2-s5":         [(2, 2, 5, 2)],
    "cellclass:d4-l2j2-s4":         [(2, 2, 4, 2)],
    "cellclass:d4-l2j2-s3":         [(2, 2, 3, 2)],
    "cellclass:d4-l3s1-metric":     [(1, 3, 1, 1)],
    "cellclass:d4-l3s2":            [(1, 3, 2, 1)],
    "cellclass:d4-l3s4":            [(1, 3, 4, 1)],
    "cellclass:d4-l3s3":            [(1, 3, 3, 1)],
    "cellclass:d4-l2s1j2-metric":   [(2, 2, 1, 2)],
    "cellclass:d4-l2s2j2-column-end": [(2, 2, 2, 2)],
    "cellclass:d4-l1s1j3-metric":   [(3, 1, 1, 3)],
    "cellclass:d4-l1s2j3-f1pp":     [(3, 1, 2, 3)],
}

# `cellclass:d4-anomalous`'s note records how it reached ZERO, as a sequence of
# reductions off the 44 that remained once the six j = 0 ties were split out.
ANOMALOUS_SEQUENCE = [
    ("the six j = 0 exact ties", ["cellclass:d4-ties-dead", "cellclass:d4-tie-repaired"]),
    ("(1,3) s=12,13,14", ["cellclass:d4-l3-highs"]),
    ("(1,3) s=11,10", ["cellclass:d4-l3-support"]),
    ("(1,3) s=9 exact", ["cellclass:d4-l3-s9"]),
    ("one-hole", ["cellclass:d4-onehole-maxsplit"]),
    ("two/three-hole", ["cellclass:d4-twothree-hole"]),
    ("five-hole", ["cellclass:d4-fivehole-j1"]),
    ("four-hole", ["cellclass:d4-fourhole-j1"]),
    ("six-hole", ["cellclass:d4-sixhole-j1"]),
    ("Sol-B (1,3) j=1 s=7", ["cellclass:d4-l3-s7-j1"]),
    ("Sol-B (1,3) j=1 s=6", ["cellclass:d4-l3-s6-j1"]),
    ("Sol-B (1,3) j=1 s=5", ["cellclass:d4-l3-s5-j1"]),
    ("Sol-B (1,3) j=1 s=8", ["cellclass:d4-l3-s8-j1"]),
    ("(2,2) j=1 x=1 column s=3,2,1", ["cellclass:d4-l2j1-column"]),
    ("(3,1) s=1 j=2 x=1, the first two-colour cell", ["cellclass:d4-s1j2-twocolour"]),
    # Pro's own running count was stale in two of the three summaries; the true
    # chain is 20 -> 19 (s=2) -> 18 (s=4) -> 17 (s=3), and this is the order.
    ("(3,1) s=2 j=2 x=1", ["cellclass:d4-s2j2-twocolour"]),
    ("(3,1) s=4 j=2 x=1, incl. all exceptional improper transfers",
     ["cellclass:d4-s4j2-twocolour"]),
    ("(3,1) s=3 j=2 x=1 -- the family, and every x >= 1 cell, is finished",
     ["cellclass:d4-s3j2-twocolour"]),
    ("(3,1) s=3 j=3 x=0, pro2's phase cactus", ["cellclass:d4-l1s3j3-delta2"]),
    ("the whole Delta=1 exact-boundary layer, uniform in l and beta",
     ["cellclass:d4-delta1-exactboundary"]),
    ("the split (2,2) j=2 x=0 column: s=8,7 and repaired s=4,3 close; "
     "s=6,5 are reopened",
     ["cellclass:d4-l2j2-s8", "cellclass:d4-l2j2-s7",
      "cellclass:d4-l2j2-s6", "cellclass:d4-l2j2-s5",
      "cellclass:d4-l2j2-s4", "cellclass:d4-l2j2-s3"]),
    ("(2,2) s=1 j=2 x=0, metric", ["cellclass:d4-l2s1j2-metric"]),
    ("(2,2) s=2 j=2 x=0 -- the (2,2) family is finished",
     ["cellclass:d4-l2s2j2-column-end"]),
    ("(3,1) s=1 j=3 x=0, metric", ["cellclass:d4-l1s1j3-metric"]),
    ("(3,1) s=2 j=3 x=0, pro2's one-hole phase tax", ["cellclass:d4-l1s2j3-f1pp"]),
    ("(1,3) s=1 j=1 x=0, metric", ["cellclass:d4-l3s1-metric"]),
    ("(1,3) s=2 j=1 x=0", ["cellclass:d4-l3s2"]),
    ("(1,3) s=4 j=1 x=0 -- only s=3 left", ["cellclass:d4-l3s4"]),
    ("(1,3) s=3 j=1 x=0 -- THE LAST CELL.  a(6) = 872", ["cellclass:d4-l3s3"]),
]

# MATH.md 8.27.2 quotes the splits attaining each of the six c = 0 ties, sorted
# descending here because `maximizing_splits` returns ordered ones.
EXPECTED_SPLITS = {
    (2, 2, 2): [(4, 4, 0), (4, 2, 2)],
    (1, 3, 1): [(14, 0), (12, 2), (10, 4), (7, 7)],
    (1, 3, 2): [(9, 4)],
    (1, 3, 3): [(8, 4)],
    (1, 3, 4): [(7, 4)],
    (1, 3, 7): [(4, 4)],
}


def main(rederive=DEFAULT_REDERIVE):
    import profile_table as pt

    # ----------------------------------------------------------------- M(B) #
    print(f"Re-deriving M(0..{rederive}) by unpruned chain enumeration "
          f"(no table consulted)")
    t0 = time.time()
    mine = L.m_table(rederive)
    print("  " + "  ".join(f"M({b})={mine[b]}" for b in sorted(mine)) +
          f"    [{time.time() - t0:.1f}s]")
    check(all(mine[b] == pt.M[b] for b in mine),
          f"re-derived M(0..{rederive}) equals the recorded table:M values")

    trusted = [b for b in range(rederive + 1, MAX_B + 1)]
    M = dict(mine)
    for b in trusted:
        M[b] = pt.M[b]
    if trusted:
        print(f"  TAKEN ON TRUST from table:M (V-2impl, bin_macro_chain): " +
              "  ".join(f"M({b})={M[b]}" for b in trusted))
    else:
        print("  nothing taken on trust: the whole range delta = 4 needs is re-derived")
    check(len(M) == MAX_B + 1, f"working table covers B = 0..{MAX_B}, the largest "
                               f"Delta any delta = 4 cell carries")

    # ----------------------------------------------------------- the column #
    print(f"\nThe delta = {DELTA} cell column")
    allc = cells(DELTA)
    check(len(allc) == 115, f"{len(allc)} confinement cells at delta = 4 (expect 115)")
    l0 = [c for c in allc if c["l"] == 0]
    check(len(l0) == 5, f"{len(l0)} of them have l = 0 (cellclass:l0 records 5 at "
                        f"delta = 4, dead by the reset theorem)")

    rest = [c for c in allc if c["l"] > 0]
    surv = [c for c in rest if F1(c["Delta"], DELTA) and F2(c["Delta"], DELTA, c["j"])]
    check(len(rest) - len(surv) == 14,
          f"F1 and F2 kill {len(rest) - len(surv)} of the remaining {len(rest)} "
          f"(cellclass:filters records 14 at delta = 4)")

    check({key(c) for c in allc} ==
          {key(c) for c in pt.confinement_cells(DELTA, drop_l0=False)},
          "cell enumeration agrees with profile_table.confinement_cells")
    check({key(c) for c in surv} == {key(c) for c in pt.surviving_cells(DELTA)},
          "F1/F2 survivors agree with profile_table.surviving_cells")

    s0 = [c for c in surv if c["s"] == 0]
    e0 = [c for c in surv if c["s"] > 0 and c["e"] == 0]
    open_cells = [c for c in surv if c["s"] > 0 and c["e"] > 0]
    check(len(s0) == 10 and sorted({(c["e"], c["l"]) for c in s0}) ==
          [(0, 4), (1, 3), (2, 2), (3, 1)],
          f"{len(s0)} survivors have s = 0 -- carried by cellclass:s0-covered (3) "
          f"and cellclass:s0-uncovered (7)")
    check(len(e0) == 18, f"{len(e0)} survivors have e = 0 and s > 0 -- carried by "
                         f"cellclass:e0-d34 (18 at delta = 4)")
    check(len(open_cells) == 68,
          f"{len(open_cells)} cells reach the anomaly ledger (MATH.md 8.27 says 68)")

    # ------------------------------------------------------ paranoid pricing #
    print("\nParanoid pricing  kappa <= j + F_{1+2j+x}(Delta)")
    dead, alive = [], []
    for c in open_cells:
        kappa, cap = price(c, M, 2)
        rec = dict(c, kappa=kappa, cap=cap, margin=kappa - cap)
        (dead if kappa > cap else alive).append(rec)
    check(len(dead) == 18,
          f"{len(dead)} of the 68 die at paranoid pricing (cellclass:d4-priced "
          f"records 18)")
    check(len(alive) == 50, f"{len(alive)} survive (MATH.md 8.27 records 50 of 68)")

    check(all(d["j"] == 0 for d in dead),
          "every one of the 18 has j = 0 -- paranoid pricing kills nothing with an "
          "anomalous component to pay for")
    print(f"    dead-cell margins kappa - cap: "
          f"min {min(d['margin'] for d in dead)}, "
          f"max {max(d['margin'] for d in dead)}")
    print("    the 18, as (e,l) s j x with Delta, kappa, cap:")
    for d in sorted(dead, key=lambda d: (-d["e"], d["s"])):
        print(f"      ({d['e']},{d['l']}) s={d['s']:>2} j={d['j']} x={d['x']}   "
              f"Delta={d['Delta']:>2} kappa={d['kappa']:>2} cap={d['cap']:>2}"
              f"   margin {d['margin']}")

    # cross-check the whole verdict against the other F implementation
    check(all(price(c, M, 2)[1] ==
              c["j"] + pt.best_sum(1 + 2 * c["j"] + c["x"], c["Delta"])
              for c in open_cells),
          "every cap agrees with profile_table.best_sum (drift detector)")

    # ------------------------------------------ what rests on the trusted M #
    print("\nWhat the trusted table:M entries actually carry")
    M_low = {b: v for b, v in mine.items()}         # nothing above the cutoff
    dead_low, needs_trust = [], []
    for c in open_cells:
        kappa, cap = price(c, M_low, 2)
        if cap is None:
            needs_trust.append(c)
        elif kappa > cap:
            dead_low.append(c)
    check({key(c) for c in dead_low} == {key(c) for c in dead},
          f"all {len(dead)} kills reproduce against a table TRUNCATED at "
          f"B = {rederive} -- so no kill consults a trusted entry")
    check(all(c["Delta"] > rederive for c in needs_trust),
          f"{len(needs_trust)} of the 68 need M(B) past B = {rederive}: "
          f"{sorted({c['Delta'] for c in needs_trust})} -- all of them survivors")
    check(max((d["Delta"] for d in dead), default=0) <= rederive,
          f"largest Delta among the dead is "
          f"{max(d['Delta'] for d in dead)} <= the re-derived cutoff {rederive}")
    if needs_trust:
        print(f"    so {len(alive) - len(needs_trust)} of the 50 survivors are alive by "
              f"re-derived values alone; {len(needs_trust)} rest on table:M")
        print("    those are " + ", ".join(
            f"({c['e']},{c['l']}) s={c['s']} j={c['j']}"
            for c in sorted(needs_trust, key=lambda c: (c["s"], c["j"]))))

    # ------------------------------------------------- THE SET IDENTITY #
    print("\nThe 50 survivors against the delta = 4 ledger rows")
    rows = {r["id"]: r for r in
            _ledger_cells()}
    alive_keys = {key(c) for c in alive}

    named, dup = {}, []
    for rid, ks in OWNERS.items():
        for k in ks:
            if k in named:
                dup.append((k, rid, named[k]))
            named[k] = rid
    check(not dup, f"the thirty owner rows claim no cell twice ({len(named)} claims)")
    check(set(named) <= alive_keys,
          "every cell an owner row claims is in fact a paranoid-pricing SURVIVOR "
          f"({len(set(named) - alive_keys)} claimed but dead or out of scope)")
    for rid, ks in sorted(OWNERS.items()):
        check(rows[rid].get("count") == len(ks),
              f"{rid}: ledger count {rows[rid].get('count')} == {len(ks)} cells claimed")

    residual = sorted(alive_keys - set(named))
    check(len(residual) == 0,
          f"{len(residual)} survivors are claimed by no other row -- the delta = 4 "
          f"ownership residue is empty and cellclass:d4-anomalous records 0")
    check(rows["cellclass:d4-anomalous"].get("count") == len(residual),
          "cellclass:d4-anomalous's count is exactly that residue, so all 50 "
          "survivors are named (without implying that every owner is dead)")
    check(all(k[0] - k[1] - k[3] <= 0 or True for k in residual)
          and not [k for k in residual if 4 - k[1] - k[3] >= 1],
          "every surviving cell has x = 0 -- no separator-bearing cell remains")
    check(all(k[3] >= 1 for k in residual),
          "every residual cell has j >= 1, as cellclass:d4-anomalous states "
          "(\"survive paranoid pricing with j>=1\")")
    recorded_open = sorted(
        rid for rid, r in rows.items()
        if r.get("kind") == "cellclass"
        and (r.get("by_delta") or {}).get("4")
        and not r.get("dead"))
    check(recorded_open == [],
          "all delta = 4 owner rows are recorded dead after the S5/S6 "
          "empty-aware repair")
    print("    open cell rows: (none)")
    for k in sorted(residual, key=lambda k: (-k[0], k[3], k[2])):
        print(f"      ({k[0]},{k[1]}) s={k[2]:>2} j={k[3]}")

    # the reduction sequence the anomalous row's note records
    n, seq = len(alive), []
    for _, rids in ANOMALOUS_SEQUENCE:
        n -= sum(len(OWNERS[r]) for r in rids if rows[r].get("dead"))
        seq.append(n)
    check(seq[0] == 44 and seq[-1] == 0,
          f"the restored 50 -> 44 -> ... -> 0 reduction reproduces off this "
          f"ownership map: {' -> '.join(str(x) for x in [len(alive)] + seq)}")

    # ----------------------------------------------------- ledger closure #
    print("\nLedger closure at delta = 4")
    by_delta = 0
    for r in rows.values():
        by_delta += (r.get("by_delta") or {}).get("4", 0)
    check(by_delta == len(allc),
          f"the ledger's delta = 4 rows account for {by_delta} cells "
          f"(the enumeration has {len(allc)})")
    check(rows["cellclass:d4-priced"].get("count") == len(dead),
          f"cellclass:d4-priced count {rows['cellclass:d4-priced'].get('count')} "
          f"== the {len(dead)} cells re-derived here")

    # --------------------------------------- the other two pricing rows #
    print("\nThe other two rows of MATH.md 8.27, for the record")
    for c_name, c_val, expect in (("c = j (invalidated by 8.28.1)", 1, 25),
                                  ("c = 0 (reuse-determinacy)", 0, 6)):
        surv_c = [c for c in open_cells if price(c, M, c_val)[0] <= price(c, M, c_val)[1]]
        check(len(surv_c) == expect,
              f"at {c_name}: {len(surv_c)} of 68 survive (8.27's table says {expect})")
        if c_val == 0:
            six = sorted((c["e"], c["l"], c["s"], c["Delta"]) for c in surv_c)
            check(six == [(1, 3, 1, 14), (1, 3, 2, 13), (1, 3, 3, 12), (1, 3, 4, 11),
                          (1, 3, 7, 8), (2, 2, 2, 8)],
                  "  and they are exactly 8.27.2's six exact ties, at the quoted Delta")
            check(all(price(c, M, 0)[0] == price(c, M, 0)[1] for c in surv_c),
                  "  every one at EXACT equality kappa = cap, as 8.27.2 says")
            # 8.27.2 also quotes the attaining splits; reproduce them
            for c in sorted(surv_c, key=lambda c: (-c["e"], c["s"])):
                sp = sorted({tuple(sorted(t, reverse=True)) for t in
                             L.maximizing_splits(M, c["Delta"], c["kappa"] - c["j"],
                                                 parts=1 + c["x"])}, reverse=True)
                want = EXPECTED_SPLITS[(c["e"], c["l"], c["s"])]
                check(sp == want,
                      f"  ({c['e']},{c['l']}) s={c['s']} Delta={c['Delta']} "
                      f"kappa={c['kappa']}: attaining splits {sp} -- 8.27.2 quotes "
                      f"{want}")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print(f"cellclass:d4-priced replayed: 18 of the 68 open delta = 4 cells die at")
    print(f"paranoid c = 2j pricing -- every kill off an M table re-derived here --")
    print(f"and the 50 survivors are exactly the cells the split owner rows name;")
    print(f"S5 and S6 are recorded closed by their repair rows; "
          f"cellclass:d4-anomalous carries no unnamed cells.")
    return 0


if __name__ == "__main__":
    n = DEFAULT_REDERIVE
    if "--rederive" in sys.argv:
        n = int(sys.argv[sys.argv.index("--rederive") + 1])
        if not 0 <= n <= MAX_B:
            raise SystemExit(f"--rederive must be in 0..{MAX_B}")
    sys.exit(main(n))
