"""What the VERIFIED M(B) table already implies about every delta = 4 profile.

Pro's packet decomposition (round 3, §7): cut the chronological route at each of
the `eta` paid routing anomalies (overlength connector, internal expensive jump,
component revisit).  That leaves

    r = eta + 1

exact chains of interval-gap macros, whose exposed gap budgets B_i satisfy
sum B_i <= Delta.  Each chain of distinct macros with budget B holds at most M(B)
components, so

    kappa  <=  max { sum_i M(B_i) : sum_i B_i <= Delta, r parts }.

Pro applied this only at Delta = 4 with the linear guess max = 4r + 6.  But the
verified table is NOT linear -- M(2) + M(2) = 14 while M(4) = 10, so SPREADING
budget across chains beats concentrating it -- and the true maximum has to be
computed by partition, not guessed.  Doing that narrows every profile.

With  kappa = 24 - 4l + Delta + beta,  e + l = 4,  eta = e - beta,  and Pro's
side conditions (Delta <= 5l from the split tax; beta > 0 => s >= beta + 1 where
s = 5l - Delta), this file reports exactly which (l, Delta, beta) survive.

STATUS.  The M(B) values are [V] (src/port_macros.py, and B = 0..5 plus the 536
prefix count agree with Pro digit for digit).  The DECOMPOSITION is Pro's and is
currently under audit by Pro itself -- specifically whether a component revisit
breaks the "chains of DISTINCT macros" hypothesis.  So read this as: what the
verified table implies IF the packet decomposition is sound.  Flagged [?] until
that is settled.

Run:  python src/profile_table.py
"""

from __future__ import annotations

import sys
from functools import lru_cache

# verified in src/port_macros.py; B = 0..5 match GPT-Pro exactly
M = {0: 4, 1: 4, 2: 7, 3: 7, 4: 10, 5: 10,
     6: 11, 7: 13, 8: 14, 9: 15, 10: 16, 11: 17, 12: 19, 13: 19,
     # bin_macro_chain (C), B = 14..19 by FULL unpruned enumeration, B = 20 pruned
     14: 22, 15: 22, 16: 22, 17: 24, 18: 24, 19: 25, 20: 25}
# M(B) - B  =  4 3 5 4 6 5 5 6 6 6 6 6 7 6 | 8 7 6 7 6 6 5
# so `M(B) <= B + 6` and `<= B + 7` are BOTH FALSE: the gap reaches exactly 8 at
# B = 14 and nowhere else.  (0,4) needs a gap of 8, so (0,4) survives at Delta = 14
# and at no other deficiency.
#
# Delta >= 21 needs no search.  Supports are pairwise-disjoint subsets of the 120
# rotation classes with |A_q| = 5 - q exactly, so a chain of length L with budget B
# obeys 5L - B <= 120, i.e. M(B) <= 24 + B/5.  Survival of (0,4) needs
# 8 + Delta <= 24 + Delta/5, i.e. Delta <= 20.  So the table above is complete for
# the (0,4) column.
MAX_B_COUNTING = 20        # beyond this the counting bound alone kills (0,4)
MAX_B = max(M)


@lru_cache(maxsize=None)
def best_sum(r: int, budget: int) -> int | None:
    """max sum of M over r chains with total exposed budget <= budget.

    None when some needed M(B) is beyond the verified table.
    """
    if r == 0:
        return 0
    best = None
    for b in range(min(budget, MAX_B) + 1):
        if b not in M:
            continue
        rest = best_sum(r - 1, budget - b)
        if rest is None:
            continue
        cand = M[b] + rest
        if best is None or cand > best:
            best = cand
    # if the budget exceeds the verified table we cannot claim a maximum
    if budget > MAX_B * r:
        return None
    return best


def analyse(delta: int = 4, conservative: bool = False):
    """delta = e + l is the total excess; length = 867 + delta.

    conservative=True adds `eta` to every cap, covering the SPLIT-COMPONENT LEAK
    found by harvesting real objects (MATH.md 8.19): a component whose omitted
    incidences are NOT one contiguous h-interval pays internal defect only
    1..q-1 and its transfer is not P^q, so it is not an interval-gap macro at all
    -- yet it still counts towards kappa.  Each such component costs at least one
    unit of defect, so there are at most `eta` of them, giving

        kappa <= max sum_i M(B_i)  +  eta.

    For e = 0 there is no defect to spend, so no component can be split or closed
    and the two agree: the e = 0 strata need no such allowance.
    """
    rows = []
    for l in range(0, delta + 1):
        e = delta - l
        for Delta in range(0, 5 * l + 1):
            s = 5 * l - Delta
            for beta in range(0, e + 1):
                eta = e - beta
                if beta > 0 and s < beta + 1:        # a cycle needs 2 loop vertices
                    continue
                kappa = 24 - 4 * l + Delta + beta
                r = eta + 1
                cap = best_sum(r, Delta)
                if cap is not None and conservative:
                    cap += eta
                rows.append(dict(l=l, e=e, Delta=Delta, beta=beta, eta=eta, s=s,
                                 kappa=kappa, r=r, cap=cap,
                                 dead=(cap is not None and cap < kappa),
                                 unknown=(cap is None)))
    return rows


def main() -> int:
    rows = analyse()
    print("Every delta = 4 profile, against the VERIFIED M(B) table")
    print("(kappa needed vs max components the packet decomposition allows)\n")
    print(f"  {'(e,l)':>7} {'Delta':>5} {'beta':>4} {'eta':>3} {'s':>3} "
          f"{'kappa':>5} {'r':>2} {'cap':>5}  verdict")
    live = []
    for row in rows:
        if row["Delta"] > 5 * row["l"]:
            continue
        cap = row["cap"]
        if row["unknown"]:
            verdict = "needs M(B) past the verified table"
        elif row["dead"]:
            verdict = "DEAD"
        else:
            verdict = "alive" + ("  (equality)" if cap == row["kappa"] else "")
            live.append(row)
        print(f"  ({row['e']},{row['l']}) {row['Delta']:>7} {row['beta']:>4} "
              f"{row['eta']:>3} {row['s']:>3} {row['kappa']:>5} {row['r']:>2} "
              f"{str(cap):>5}  {verdict}")

    print("\nSurvivors, by profile:")
    byprof: dict = {}
    for row in live:
        byprof.setdefault((row["e"], row["l"]), []).append((row["Delta"], row["beta"]))
    for prof in sorted(byprof, reverse=True):
        print(f"  (e,l) = {prof}: " +
              ", ".join(f"Delta={d} beta={b}" for d, b in sorted(byprof[prof])))
    unk_by_prof: dict = {}
    for row in rows:
        if row["unknown"] and row["Delta"] <= 5 * row["l"]:
            unk_by_prof.setdefault((row["e"], row["l"]), []).append(row["Delta"])
    for prof in [(4, 0), (3, 1), (2, 2), (1, 3), (0, 4)]:
        if prof in byprof:
            continue
        if prof in unk_by_prof:
            ds = sorted(unk_by_prof[prof])
            print(f"  (e,l) = {prof}: no survivor is DECIDED alive, but "
                  f"Delta = {ds} are UNDETERMINED (need M(B) past the table) "
                  f"-- NOT dead")
        else:
            print(f"  (e,l) = {prof}: ** NO SURVIVORS -- PROFILE DEAD **")

    unknown = [r for r in rows if r["unknown"] and r["Delta"] <= 5 * r["l"]]
    if unknown:
        print(f"\n{len(unknown)} cases need M(B) beyond B = {MAX_B} "
              f"(the C port, task #16):")
        for row in unknown[:12]:
            print(f"  (e,l)=({row['e']},{row['l']}) Delta={row['Delta']} "
                  f"beta={row['beta']} r={row['r']} kappa={row['kappa']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())


# --------------------------------------------------------------------------- #
# GPT-Pro's safe excision bound (2), and the confinement cell enumeration.
#
# A cold-context audit on 2026-07-25 flagged that the safe bound had been used in
# the write-up and reported as "reimplemented independently" while existing only
# as an ad-hoc shell one-liner -- a violation of this project's own rule that a
# claim must live in code.  Both are committed here.
# --------------------------------------------------------------------------- #

def safe_cap(eta: int, Delta: int) -> int | None:
    """GPT-Pro bound (2): kappa <= eta_rev + eta_int + F_{1+eta+eta_rev}(Delta).

    Maximised over every split of `eta` into (eta_conn, eta_int, eta_rev), which
    is the conservative reading.  Reduces to the old `F_{eta+1}(Delta)` exactly in
    the sector eta_int = eta_rev = 0.  MATH.md 8.20.2.
    """
    best = None
    for rev in range(eta + 1):
        for it in range(eta - rev + 1):
            f = best_sum(1 + eta + rev, Delta)
            if f is None:
                continue
            cand = rev + it + f
            best = cand if best is None else max(best, cand)
    return best


def confinement_cells(delta: int, drop_l0: bool = True):
    """The unconditional (e, l, s, B) cells of MATH.md 8.22.4.

    B >= kappa = v - s + beta and B + x = v - s + e give B = v - s + j, x = e - j,
    j = 0..e -- so each (e, l, s) has exactly e+1 values of B.  `l = 0` is dropped
    by default: it is dead unconditionally by the reset theorem.
    """
    out = []
    for l in range(delta + 1):
        if drop_l0 and l == 0:
            continue
        e = delta - l
        v = 24 + l
        for s in range(5 * l + 1):
            for j in range(e + 1):
                out.append(dict(e=e, l=l, s=s, Delta=5 * l - s,
                                v=v, B=v - s + j, x=e - j, j=j))
    return out


# --------------------------------------------------------------------------- #
# GPT-Pro's two unconditional structural filters (MATH.md 8.23).
#
# F1  Delta + delta >= (n-3)! - 1                    from the generalized
#     reset/phase-packet theorem kappa <= (n-1)Delta + beta + (n-2)(e+1)
# F2  (n-3)Delta + (n-2)delta + (n-1)(j-beta) >= (n-2)! - (n-2)
#     from the exact-tree-chain lemma (chain length <= (n-2)(D+1))
#
# Both are UNCONDITIONAL: no interval macros, no exotic-skip assumption, no
# q-reduction.  Both are attained with EQUALITY by the n=4 minimum, both n=5
# minimal strata, and Houston's 872 -- only our 873 has slack.
# --------------------------------------------------------------------------- #

def filter_F1(n: int, Delta: int, delta: int) -> bool:
    from math import factorial
    return Delta + delta >= factorial(n - 3) - 1


def filter_F2(n: int, Delta: int, delta: int, j: int, beta: int = 0) -> bool:
    from math import factorial
    return ((n - 3) * Delta + (n - 2) * delta + (n - 1) * (j - beta)
            >= factorial(n - 2) - (n - 2))


def beta_max(Delta: int, delta: int, j: int, s: int) -> int:
    """Unconditional branch bound (13): beta <= min(j, s-1, (F2 slack)/5)."""
    return max(0, min(j, max(0, s - 1), (3 * Delta + 4 * delta + 5 * j - 20) // 5))


def surviving_cells(delta: int, n: int = 6, drop_l0: bool = True):
    """confinement_cells filtered by F1 and F2.  189 -> 149 at n = 6."""
    out = []
    for c in confinement_cells(delta, drop_l0=drop_l0):
        if filter_F1(n, c["Delta"], delta) and filter_F2(n, c["Delta"], delta, c["j"], 0):
            c = dict(c, beta_max=beta_max(c["Delta"], delta, c["j"], c["s"]))
            out.append(c)
    return out
