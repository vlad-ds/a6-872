# Superpermutation n = 6 — mathematical findings

Living document. Every numbered claim carries a status tag:

- **[V]** verified by code in this repo (test or reproducible run named inline)
- **[L]** taken from the literature, with a source
- **[?]** believed but not yet verified here — do not build on it

Last updated: 2026-07-26.

---

## Section index — READ THIS FIRST

Numbering is out of order: concurrent agent writes on 2026-07-25 inserted sections and
one collision was repaired by renumbering (see OPS.md §7, standing rule on shared docs).
Use this index, not the numbers.

| § | topic | status |
|---|---|---|
| 1–7 | problem, bookkeeping, Chaffin function, `G_6` structure, the proved cap | [V] |
| 8 | where 867 comes from; the `h`-orbit derivation | [V] |
| 8.5 | chain-decomposition bound — **dead** (`rho = 5.375`) | [V] negative |
| 8.55 | the wall, measured on the decision problem (×42/slack) | [V] superseded by better engines |
| 8.6 | audit of the Raudvere Lean proof — foundations pass | [V] |
| 8.7 | the defect algebra; `defect >= 0` proved for simple paths | [V] |
| 8.8 | the `l > 0` counting framework; **split tax** `s <= 5l`; `r == 0` | [V] |
| 8.9 | **SATURATION** — 867 is the ceiling of per-edge additive statistics | [V] |
| 8.9.2 | model note: improper edges are legal here | [V] |
| 8.11 | incidence decomposition `e = beta + eta` | [V] |
| 8.12 | port theorem `Q^4 = 1` | **[SKETCH]** — gap (G1) |
| 8.13 | **phase-cell reset theorem** `kappa <= (n-2)(1+eta)` — raw form, valid only when every component is full (`h_reset = 0`); the general form charges reset components: `kappa <= (n-1) h_reset + (n-2)(1+eta)` (§8.23.1); transfer convention pinned in the *virtual*-state dictionary of §8.19.1 | [V] on all witnesses including the nonsaturated 872 (raw form fails there, 6 > 4, exactly as the general form predicts); the theorem itself is GPT-Pro's, its `l >= 1` extension is [?] |
| 8.35 | **four exact `(1,3)` closures** at `s=7,6,5,8`: all 21,698 residuals exhausted, zero four-port completions, fresh provider cross-checks and live independent replay; concurrent Pro rebase plus this sweep gives **185 dead / 24 open**; family-generic closure and deterministic sharding delivered with an explicit conditional-stream trust boundary | [V-orch] computation, [L] canonical reduction |
| 8.34 | **`L`-tier audit**: fourteen items reduce to exactly two standing lemmas, `pro-L3` and the general reset inequality; missing dependency edge repaired; Pro's `Delta=6,j=1` closure gives `29 -> 28` | [V / L] |
| 8.33 | frontier reductions `38 -> 36 -> 32 -> 31 -> 29`; separator producer and capacity sweep; the one-component diagonal programme reaches its boundary | [V-2impl / L] |
| 8.32 | nine-dimensional homology verified and narrowed; telescoping identity closes the proposed kill programme | [V-2impl] |
| 8.31 | **`(1,3) s=9` UNSAT** so **38 open** at that checkpoint (now 24, §8.35), and no cell has positive structural evidence; **H2 alert RESOLVED** — metric H2 false, canonical `H2'` true, anomaly ledger and rung 871 restored (`sigma=2` audit reproduced, `all_skips_old=0`); R0 provider completeness crosschecks now **PASS at `s=5,6,7,8,9`**; **mass-15 census done** (1,860 realizable orbits) and the **entered-loop layer materialized** (6,408,453 covers, no ZDD needed); orbit-ordering defect found and fixed, our fix byte-identical to Pro's | [V / open] |
| 8.30 | **`a(6) >= 871`** — last two `delta=3` cells by exhaustive closure (1.42e9 states, 0 accepting); the named `(1,3) s=9` candidate is now exact canonical UNSAT, leaving `38` cells to decide `a(6) in {871,872}`; `Gamma` isomorphism verified 720/720; `l=2` census reproduced (216,324 -> **14,400** by parity); every known 872 has `j=0` while every open cell has `j>=1` | [V] computation, [L] canonical reduction |
| 8.29 | **ENDGAME PHASE**: F2 proved (kills all `delta<=1`, so **`a(6)>=870` is search-free**); root-transversal `j>=1` coverage + the six-skeleton negative; outer-`K_6` isomorphism and the `l=1` pentad theorem; **uniform anomalous-kernel theorem** — the frontier is one algorithm in `(s,j,x,beta)`; four negatives (no phase transport, fibers priced `c<=Delta`, no non-interleaving, reuse-determinacy false); **`s=1` forbids improper transitions**; **every 872 is saturated and reset-extremal**; historical `50 -> 43`, then exact closures and support refinements give **171 dead / 38 open** (now 173 / 36, §8.33) and establish **`a(6)>=871`** at effective ledger tier [L] | [V] steps, [receipts] closures, [L] promotion |
| 8.28 | **Pro's six ties**: conclusion CONFIRMED but its certificate for `(1,3,s=7)` REFUTED (supports vs entered loops) and REPLACED by the §8.18 extra-loop test, margin 5; revisit counterexample verified so **`delta=3` REOPENED**; `91 -> 50` | [V] |
| 8.27 | **triage of the 91**: `delta=3` dies at Pro's own pricing with margins 3-8; **the endgame is 6 exact-tie cells** with pinned splits; Pro's lemmas also re-prove `(0,1)`, the weakest rung | [V] |
| 8.26 | **clean-component reduction DISCHARGED** at arbitrary surplus via a first-occurrence normal form; no `M_sigma` needed; all 9 `delta=2` cells dead by margins of 9-11 → **`a(6) >= 870`**, conditionality MOVED to Pro's Lemmas 1-3 + the uncertified `delta=1` rung; `130 -> 91` | [V] arithmetic, **[L]** lemmas |
| 8.25 | **Houston is unconditionally optimal among SATURATED paths** (F1 with `Delta=0` forces `delta>=5`). **8.25.2 CORRECTED**: 512 unsaturated 872s exist in `data/witnesses_872/`, so unsaturation reaches parity; the question is whether it can gain a unit | [V], one claim retracted |
| 8.24 | **Sol #1: 7 more cells dead** ((2,2,s=0), (3,1,s=0)); confinement theorem **proved twice independently**; profile-7 receipts re-summed here (320/320, partition provably complete) | [V] receipts, engine unread |
| 8.23 | **two unconditional filters** F1 `Delta+delta>=5`, F2 `3Delta+4delta+5(j-beta)>=20`: **189 -> 149 cells**, `delta=2` **23 -> 12, all forests**; tight on Houston | [V] |
| 8.22 | **BLOCK/COMPONENT CONFINEMENT**: `B >= kappa = v-s+beta`; `B = v-s+j`, `x = e-j`, `j=0..e`; the problem becomes **189 finite cells**, 0 of them decided in this repo | [V] identities; the 2 'done' cells are **[agent]**, see 8.21.4 |
| 8.21 | **the `s=0` slice is finite**: `B + x = (L-843) - s`; 19 cases decide `delta <= 4` at `s=0`. `(1,3,15)` reported dead by an outside thread — **[agent], no receipts in this repo** | [V] arithmetic, **[agent]** verdict |
| 8.20 | **REVISIT AUDIT**: `sum B_i <= Delta` is false (a revisit manufactures 5 budget units); **`delta=3` REOPENED and `a(6)>=871` RETRACTED**; `(0,4)` killed a 2nd way; Test C retracted | [V] |
| 8.19 | **`q>=1` sector validated on 36,659 manufactured components**; our `q>=1` break-state convention CORRECTED (no result moves); interval model unconditional for `e=0`; **split-component leak** for `e>=1` | [V] |
| 8.18 | `(0,4, Delta=14)` killed by the extra-loop test (calibrated: permits Houston and the n=5 witnesses, forbids this) — **conditional on the q-reduction**, and NOT independent of 8.20.3 | [V] argument, **[?]** hypothesis |
| 8.17 | **`M(B)` completed in C**: gap hits 8 only at `B=14`; `(0,4)` dead except `Delta=14` (pinned to ONE chain); **`delta=3` closed** so the frame gives `a(6) >= 871` | [V] table, **[?]** decomposition |
| 8.16 | **calibration of the macro machinery**: derives `a(4)=33`, `a(5)=153`, and `n=6` `delta=1` empty; three caveats incl. the unvalidated `q>=1` sector | [V] |
| 8.15 | **the profile table** from the verified `M(B)`: `(3,1)` DEAD, `(0,4)` dead for `Delta <= 13`, both of Pro's ranked targets dead; `M(B) <= B+6` refuted | [V] table, **[?]** decomposition |
| 8.14 | **interval-gap macro tables** (Pro Tests A, B) reproduced; `M(B)` extended past Pro; **`(0,4)` dead for `Delta <= 9`**; **§8.13.5 superseded** | [V] |
| 8.10 | *(placed after §9)* upper-bound side: stratum exhaustions 868–871 | **agent-written; only §8.10.1 verified by the orchestrator** |
| 9 | literature recon facts | [L] |

**Orchestrator-verified vs not.** Everything above is reproduced by the orchestrator
*except* §8.10.2 onwards (symmetric-871 theorems and exhaustions), which was written by
a subagent and has **not** been independently re-run. Treat those as [agent] until
checked. §8.10.1 (the `l = 0` column is empty up to 871) **was** verified: 789,180,586
nodes, 59.9 s, reproduced exactly, and cross-validated against a second engine.

---

## 1. The problem

A *superpermutation* on `n` symbols is a string over an `n`-letter alphabet
containing all `n!` permutations of the alphabet as contiguous substrings.
`a(n)` denotes the minimum length. OEIS [A180632](https://oeis.org/A180632).

```
n        1   2   3    4     5      6        7
a(n)     1   3   9   33   153   ?      ?
                                 867..872  5884..5906
```

**[L]** `a(1..5) = 1, 3, 9, 33, 153`; `867 <= a(6) <= 872`. A180632 carries the
keyword `more`; `a(6)` is recorded only as an inequality. Citable status as of
2026-07-25:

| bound | value | status |
|---|---|---|
| lower, Houston–Pantone–Vatter 2018 (from an anonymous 4chan post, Sept 2011) | **867** | published, solid |
| lower, Houston's announced "+1" | 868 | **announced years ago, proof never published** (reported in Engen–Vatter, *Amer. Math. Monthly* 128 (2021) 4–24, [arXiv:1810.08252](https://arxiv.org/abs/1810.08252)) |
| lower, Raudvere Lean 4 | 868 | **claimed 2026-07-18 — seven days old.** Lean build reproduced independently by Miles Gould (no `sorry`, no `native_decide`, axioms `propext, Classical.choice, Quot.sound`); the 93 statements have **never been audited** against the intended mathematics. Author: "I'm a software developer, not a mathematician… This is a fully AI-generated result." Not on arXiv, not in OEIS. **Treat as uncertain.** |
| upper, Houston 2014 | **872** | published, ≥44,120 known witnesses ([arXiv:1408.5108](https://arxiv.org/abs/1408.5108)) |

Equivalent restatements: `a(6) >= 867` is `W(6,w) <= 719 for w <= 141`;
Raudvere would extend that to `w <= 142`.

**[V]** `a(4) = 33` and `a(5) = 153` are *reproduced from scratch* by
`src/chaffin.c` (runs `runs/table_n4.txt`, `runs/table_n5.txt`). This is the
end-to-end validation of the entire framework below.

---

## 2. Bookkeeping: length, weight, waste

Let `G_n` be the digraph on the `n!` permutations with

```
overlap(s, t) = max { k < n : last k symbols of s == first k symbols of t }
weight(s, t)  = n - overlap(s, t)          (1 <= weight <= n)
```

`weight(s,t)` is exactly the number of characters appended to a string ending
in `s` to make it end in `t`.

**Claim 2.1 [V]** (`test_out_degree_by_weight_is_k_factorial`) Every vertex has
exactly `k!` out-neighbours at weight `k` for `1 <= k <= n-1`, and
`n! - 1 - sum_{k<n} k!` at weight `n`. For `n = 6` the out-degree profile is

| weight | 1 | 2 | 3 | 4 |  5  |  6  | total |
|--------|---|---|---|---|-----|-----|-------|
| count  | 1 | 2 | 6 | 24| 120 | 566 |  719  |

**Claim 2.2 [V]** (`test_weight_is_a_metric`) `weight` satisfies the triangle
inequality: `w(a,c) <= w(a,b) + w(b,c)`. Proof: concatenating the string
realising `a -> b` with the one realising `b -> c` exhibits a string in which
`a` precedes `c` at distance `w(a,b)+w(b,c)`, and `w(a,c)` is the minimum such
distance. Verified exhaustively for `n <= 5`.

**Claim 2.3 [L,V]** A shortest superpermutation corresponds to a minimum-weight
Hamiltonian path in `G_n`, with

```
a(n) = n + min over Hamiltonian paths P of  sum of edge weights of P.
```

The `>=` direction: in any string, list the positions where a permutation
occurs; consecutive occurrences at distance `d` satisfy `d >= w(prev, next)`
(and `d = w` when `d <= n`). The `<=` direction is Claim 2.2 plus the fact that
short-cutting a covering walk to a simple path never removes permutations.

**Definition (waste).** A string of length `L` containing `p` distinct
permutations has waste `L - (n + p - 1)`. A superpermutation (`p = n!`) of
length `L` has waste `L - (n + n! - 1)`.

**[V]** (`test_waste_bookkeeping`) For `n = 6`: `L = 725 + w`.

| length | 867 | 868 | 869 | 870 | 871 | 872 | 873 |
|--------|-----|-----|-----|-----|-----|-----|-----|
| waste  | 142 | 143 | 144 | 145 | 146 | 147 | 148 |

---

## 3. The Chaffin function

```
W(n, w) := max number of DISTINCT permutations of n symbols occurring as
           substrings of a single string of waste w.
```

**Claim 3.1 [V]** `a(n) = (n + n! - 1) + min { w : W(n, w) = n! }`.
For `n = 6`: `a(6) = 725 + min{ w : W(6,w) = 720 }`.

This turns the whole problem into one question:

> **Is `W(6, 146) = 720`?** If yes, `a(6) <= 871`. If no, and `W(6,147) = 720`
> (known, since length-872 superpermutations exist), then `a(6) = 872`.

**Claim 3.2 [V, restatement]** The published lower bound `a(6) >= 867` is
*exactly* the statement `W(6, w) < 720 for all w <= 141`. Each further waste
value settled negatively moves the bound up by one:

```
W(6,142) < 720  =>  a(6) >= 868
W(6,143) < 720  =>  a(6) >= 869
...
W(6,146) < 720  =>  a(6)  = 872   (problem closed)
```

This is the **certified ladder**: every rung is a self-contained new result,
and the last rung closes a famous open problem. It is the campaign's spine.

### 3.1 Two reductions that make the search finite and small

**R1 (simple paths suffice) [V]** The maximum in `W(n,w)` is attained by a
*simple* path. Proof: given a walk, take the subsequence of first occurrences;
by Claim 2.2 the resulting simple path costs no more, and the string it
realises still contains every permutation the walk did (it may contain more).
Consequence: the DFS may mark permutations visited and never revisit — a huge
pruning win that is *not* an approximation.

**R2 (canonical start) [V]** Relabelling symbols is an automorphism of `G_n`
and acts simply transitively on the `n!` permutations, so the first permutation
of the string may be fixed to the identity `12...n`. Factor `n! = 720`.

**P1 (Chaffin prune) [V]** If the path so far has `count` permutations and `r`
waste remains, then reading the remainder of the string as a string in its own
right (starting at the current permutation) gives a string of waste `<= r`, so
it contains at most `W(n, r)` permutations, one of them already counted. Hence

```
final total <= count + W(n, r) - 1.
```

Because this needs `W(n, ·)` only at *smaller* waste, the table is built
bottom-up and each row prunes the next. This is the entire Chaffin method.

---

## 4. Structure of `G_6`

**Claim 4.1 [V]** The weight-1 edges form `(n-1)!` disjoint cycles of length
`n` (the **1-cycles**), because the unique weight-1 successor of
`a_1 a_2 ... a_n` is the cyclic rotation `a_2 ... a_n a_1`. For `n = 6`: **120
1-cycles of size 6**.

**Claim 4.2 [V]** Of the `2 * 720 = 1440` weight-2 edges of `G_6`, exactly
**720 stay inside a 1-cycle** (these are the "skip" edges `s -> shift^2(s)`)
and **720 leave it**. Each 1-cycle therefore has exactly **6 outgoing weight-2
edges, landing in 6 distinct other 1-cycles**; the induced digraph on the 120
1-cycles is 6-regular and strongly connected.

The leaving edge is `a_1 a_2 a_3 ... a_n  ->  a_3 a_4 ... a_n a_2 a_1`. On
cyclic orders it is: *remove the successor of `a_1` and reinsert it just before
`a_1`* — a different result for each of the `n` choices of `a_1`, which is why
the out-degree is `n`.

**Claim 4.3 [?]** The literature speaks of **2-cycles** partitioning the 120
1-cycles into 24 groups of 5. Computation here does *not* yet reproduce that as
a partition: the map "traverse a 1-cycle fully, then take the leaving weight-2
edge" has 144 orbits of size 5 on permutations (each 1-cycle occurring in 6 of
them, once per entry point), not 24 classes. Resolving this is **OQ-2**; the
likely reconciliation is that the standard 2-cycle fixes a distinguished symbol
as `a_1`. Nothing in the code depends on this yet.

---

## 5. Published bound formulas, checked

**Claim 5.1 [V]** (`test_published_bound_formulas`) The Houston/4chan lower
bound `n! + (n-1)! + (n-2)! + n - 3` evaluates to

| n | 3 | 4  |  5  |  6  |   7  |
|---|---|----|-----|-----|------|
| bound | 9 | 33 | 152 | 867 | 5884 |
| truth | 9 | 33 | **153** | ? | ? |

It is **tight at n = 3, 4 but one short at n = 5**. This is the single most
important calibration fact in the campaign: the only `n` where both the formula
and the truth are known and the problem is nontrivial, the formula *undershoots
by 1*. There is no evidence that `867` is close to `a(6)`, and the 5-wide gap
`867..872` at `n = 6` should not be read as "nearly settled".

**Claim 5.2 [V]** The classical recursive construction `1! + 2! + ... + n!`
gives `873` at `n = 6`; the known `872` beats it. This was the first
counterexample to the long-standing minimality conjecture.

**Claim 5.3 [?]** The expression `n! + (n-1)! + (n-2)! + (n-3)! + n - 3`
appears in the literature attached to Egan's name. At `n = 7` it gives `5908`,
whereas the published best upper bound is `5906`, so it is **not** the record
`n = 7` construction. Whether it is a lower bound, a superseded upper bound, or
misremembered here is **OQ-1**. Nothing depends on it.

---

## 6. Results computed here

### 6.1 `W(4, w)` — complete **[V]**

```
w      0  1   2   3   4   5   6
W      4  8  12  14  18  20  24   <- 24 = 4!, so a(4) = 27 + 6 = 33
```

### 6.2 `W(5, w)` — complete **[V]** (`runs/table_n5.txt`, 111 s single core)

```
w      0   1   2   3   4   5   6   7   8   9  10  11  12  13  14
W      5  10  15  20  23  28  33  36  41  46  49  53  58  62  66

w     15  16  17  18  19  20  21  22  23  24  25  26  27  28  29
W     70  74  79  83  87  92  96  99 103 107 111 114 116 118 120
```

`W(5,28) = 118 < 120` proves `a(5) >= 153`, i.e. **this computation recovers
the true `n = 5` lower bound, which the Houston formula (152) does not.**
`W(5,29) = 120` gives `a(5) = 153`.

Search cost grows steeply at the top of the table (DFS nodes): `w=26`: 4.8e4,
`w=27`: 1.3e6, `w=28`: 2.3e7, `w=29`: 2.5e8 — roughly a **factor of 11–18 per
unit of waste** in the endgame. Extrapolating that rate from `n = 6`'s
tractable range to `w = 146` is what makes the naive attack hopeless, and is
the number to beat.

### 6.3 `W(6, w)` — in progress, and it **replicates the published table** [V]

See `runs/table_n6.txt` (`./bin_chaffin 6 200`), re-checkable by
`src/verify.py`.

The published exact values are `W(6, 0..121)`, ending `W(6,121) = 643`,
produced by the **Distributed Chaffin Method Search** (Egan & Pantone,
2019–2023) at a cost of roughly **10^8 CPU-hours** — `w = 121` alone took
74 million CPU-hours and 4.4 × 10^15 search nodes. They are transcribed into
`data/published_W6.txt` (values 0–115 from the project repo; 116–121 survive
only in a Wayback snapshot of the dead results server).

**Every value computed here agrees exactly** (`test_n6_table_matches_the_
published_distributed_search`): 91/91 over `w = 0..90` at the time of writing,
0 disagreements.

This matters more than it looks. Per the literature recon: **no second
implementation has ever reproduced `W(6,w)` for any `w`, and no certificate of
any kind (DRAT/LRAT/VeriPB) has ever been produced for any superpermutation
result.** So this table is, as far as the recon could establish, the *first
independent replication* of the distributed search. The precedent for why that
matters is Rostami & Bright ([arXiv:2508.11945](https://arxiv.org/abs/2508.11945)),
who corrected a published queens-domination count at n = 16 from 43 to 371.

### 6.4 Chain structure results **[V]**

`src/chains.py`, discussed in §8.

---

## 7. A proved cap, and why it matters

**Claim 8.1 [V, proved]** `W(n, w) <= n * (w + 1)`.

*Proof.* By R1 take a simple path `P` attaining the maximum. Split `P` into
maximal runs of consecutive weight-1 edges. Every weight-1 edge is a cyclic
rotation, so a run stays inside one 1-cycle and therefore contains at most `n`
permutations. Runs are separated by edges of weight `>= 2`, each of which costs
at least 1 unit of waste, so with waste `w` there are at most `w` separators and
hence at most `w + 1` runs. Total permutations `<= n(w+1)`. ∎

*Checked:* tight for `n=5, w<=3` and `n=6, w<=?` (see the head of each table);
`W(5,29)=120` against a cap of 150; never violated in any computed row
(`verify.py` asserts it on every line).

**Why this matters.** The Chaffin prune P1 is sound with *any* valid upper
bound on `W(n,r)` in place of the exact value. So the search does **not** have
to wait for the table to be completed: use exact values where known and 8.1
above them. Concretely, for `n = 6`:

```
cap(r) = min( 720,  W_exact(r) if known else 6*(r+1) )
```

Claim 8.1 alone already gives an unconditional lower bound: `6(w+1) < 720` for
`w <= 118`, hence `a(6) >= 725 + 119 = 844`. That is much weaker than the
published 867, which is the point — **closing the gap between 844 and 867 with
a better relaxation, and then pushing past 867, is the concrete research
target.** Any function `U(w) >= W(6,w)` that is provable and satisfies
`U(146) < 720` would settle the problem outright.

---

## 8. Where 867 comes from — and exactly what would beat it

This section reconstructs the published lower bound from the structure computed
in §4, and turns "improve 867" into a finite, checkable question. It is the
main result of the opening session.

### 8.1 Runs and separators

By R1 a maximising path is simple. Split it into maximal runs of weight-1
edges; each run is an arc inside one 1-cycle (§4.1). Let `R` = number of runs.
The `R - 1` separator edges each have weight `>= 2`, i.e. cost `>= 1`, so

```
waste = sum of separator costs = (R - 1) + sum over separators of (cost - 1).
```

For a superpermutation every 1-cycle is touched, so `R >= 120`, giving
`waste >= 119` and `a(6) >= 844`. That is Claim 8.1 again, and it is weak.

### 8.2 The chain limit — where the extra 23 comes from **[V]**

Suppose every 1-cycle is traversed as one *full* run (`R = 120`). Enter a
1-cycle at `x`, traverse all 6 permutations, and you finish at
`shift^{-1}(x)`. The only cost-1 continuation is the weight-2 edge that leaves
the 1-cycle, landing at

```
h(x) = tau2(shift^{-1}(x)),      tau2(a1 a2 a3 a4 a5 a6) = a3 a4 a5 a6 a2 a1.
```

**Claim 8.2 [V]** Every orbit of `h` has size exactly 5, and visits 5 distinct
1-cycles. There are 144 such orbits; all 144 of the induced 5-element sets of
1-cycles are distinct, and each 1-cycle lies in exactly 6 of them (each of its
6 possible entry points gives a different orbit). They therefore do **not**
partition the 120 1-cycles.

So **at most 5 full 1-cycles can be chained using only cost-1 separators** —
the 6th step of an orbit returns to an already-visited 1-cycle. Hence the 120
1-cycles fall into at least `ceil(120/5) = 24` chains, and the `23` separators
between chains cost `>= 2` each:

```
waste >= 96 * 1 + 23 * 2 = 142    =>    a(6) >= 725 + 142 = 867.
```

**This reproduces the published Houston/4chan bound exactly**, and identifies
the `(n-2)! = 24` in the formula `n! + (n-1)! + (n-2)! + n - 3` as
`120 / 5 = (number of 1-cycles) / (maximum chain length)`, not as a count of
some partition. **This resolves OQ-2**: the folklore statement that 2-cycles
partition the 1-cycles into 24 classes is not what the structure does; the 24
is a covering number, not a partition size.

### 8.3 The two conditions that 867 would need — one checked, one open

For `waste = 142` to be *achievable*, the configuration above must actually be
realisable. Two separate conditions:

**(C1) The 120 1-cycles must be exactly covered by 24 pairwise disjoint
`h`-orbits.** — **[V] Such an exact cover EXISTS.** Computed by exact-cover
search over the 144 orbits (§6.4). So C1 does *not* obstruct 867, and this
particular relaxation cannot improve the bound. Negative result, but it closes
off the cheapest idea.

**(C2) The 24 chains must be linkable into a single Hamiltonian path by 23
edges of weight exactly 3**, running from each chain's last permutation to the
next chain's first. Since a chain is *forced* once its start permutation is
chosen (the cost-1 continuation `h` is unique), a chain instance is just a
starting permutation, and the search is 24 levels deep with branching at most 6
(the weight-3 out-degree is `3! = 6`).

**Claim 8.3 [V]** (`src/chains.py`) **C2 is UNSATISFIABLE for n = 6.**
Therefore, *conditional on `R = 120`*, `waste >= 143` and `a(6) >= 868`.

**Controls.** The same code, run at `n = 4` and `n = 5`, where the truth is
known, behaves exactly as it must:

| n | 1-cycles | chain len | chains | bound waste | C2 | true min waste | bound tight? |
|---|---|---|---|---|---|---|---|
| 4 |   6 | 3 |  2 |  6  | **SAT**   |  6 | yes |
| 5 |  24 | 4 |  6 | 28  | **UNSAT** | 29 | no, off by 1 |
| 6 | 120 | 5 | 24 | 142 | **UNSAT** |  ? | predicts not tight |

At `n = 5` the analogous bound is `152`, the truth is `153`, and C2 correctly
reports UNSAT. At `n = 4` C2 reports SAT, and **expanding that witness produces
the string `123412314231243121342132413214321`** — verified by
`is_superpermutation` to be a genuine superpermutation of length 33 with waste
6, edge-weight histogram `{1: 18, 2: 4, 3: 1}` exactly as the chain structure
predicts. So the machinery is validated end-to-end on a positive case, not only
on negatives.

### 8.4 What is still missing for an unconditional `a(6) >= 868`

**The `R = 120` assumption is not free.** A path may split 1-cycles into
several arcs. Write `R = 120 + s` (`s` extra splits) and let `b` be the number
of separators of cost `>= 2`. Then

```
waste >= (R - 1) + b = 119 + s + b,   so   waste <= 142  requires  s + b <= 23.
```

The `R = 120` case is `s = 0`, and Claim 8.3 kills it. The open cases are
`1 <= s <= 23`. They are harder than they look, because with a partial arc the
cost-1 continuation is no longer unique: from the end `p` of a partial arc,
**both** `tau2(p)` (leaves the 1-cycle) and `shift^2(p)` (stays, skipping one
permutation) are weight-2. The skipped permutation must be picked up by a later
run, which is exactly what increments `s`. So chains can exceed 5 runs by
paying splits, and the clean "at most 5" argument does not survive.

**RESOLVED — see [PROOF_868.md](PROOF_868.md).** The `R > 120` cases are killed by
the defect-0 analysis rather than by case enumeration: with `l = 0` the 24 entered
marked loops must *partition* `S_6`, each 1-cycle then has a **unique** valid entry
point, so it is entered once and traversed in full — forcing `R = 120` and making
blocks contiguous. C2 is therefore the complete case, and it is UNSAT. Hence
`a(6) >= 868` unconditionally.

**Novelty.** The *value* 868 is not new (Houston announced it unpublished; Raudvere
claimed a Lean proof 2026-07-18). What may be new is this *route*: an elementary
argument whose heaviest computation is 4 nodes. Unreviewed — see PROOF_868.md.

---

## 8.5 The chain-decomposition bound — derived, computed, and **dead** [V]

A natural attempt to convert §8.2 into a bound valid at *every* `w`. Split the
path at its cost-`>=2` separators into `c` maximal **chains** (maximal stretches
joined by weight-2 edges only). Let chain `i` contain `k_i` weight-2 edges.
Then `waste >= sum k_i + 2(c-1)`, i.e. `sum (k_i + 2) <= w + 2`, and

```
W(6,w)  <=  max { sum_i G(k_i) : sum_i (k_i + 2) <= w + 2 }  <=  rho * (w + 2),
```

where `G(k)` is the Chaffin function **restricted to weight-1 and weight-2
edges** and `rho = max_k G(k)/(k+2)`.

This is exact enough to be worth testing: `G(4) = 30` (five full 1-cycles
chained by `h`) gives ratio exactly `30/6 = 5`, and `rho = 5` would give
`W(6,142) <= 5 * 144 = 720` — one single permutation away from the `<= 719`
needed for `a(6) >= 868`. That is precisely the "+1" everyone is chasing.

**Computed** (`./bin_chaffin 6 60 --maxw 2`, `runs/G_n6_maxw2.txt`):

```
k    0   1   2   3   4   5   6   7   8   9  10 ...  30 ...  60
G    6  12  18  24  30  34  40  46  52  56  62 ... 172 ... 332
ratio G(k)/(k+2)                     5.00      5.11 5.20 5.09 5.17   5.375
```

**`rho >= 5.375` (attained at `k = 30`), so the bound gives
`W(6,142) <= 5.375 * 144 = 774` — worse than the Lipschitz bound of 769.
The route is dead.** Recorded because it is exactly the kind of plausible idea
that deserves to be killed cheaply and in public rather than re-attempted.

**Byproduct, and it is interesting [V].** `G(k) = W(6,k)` **identically for all
computed `k = 0..60`** — verified against `data/published_W6.txt`. So at `n = 6`
edges of weight `>= 3` appear to be *never necessary*: optimal Chaffin strings
can be built from cyclic rotations and weight-2 steps alone. This is **not** a
theorem, and it is genuinely `n`-dependent:

| n | restricted (weight <= 2) vs full |
|---|---|
| 4 | **differ at the optimum**: full reaches 24 perms at `w = 6`, restricted needs `w = 7`. The minimal 33-superpermutation *must* use a weight-3 edge (confirmed by the §8.3 witness, histogram `{1:18, 2:4, 3:1}`) |
| 5 | differ in the middle (`W(5,17) = 79` vs `78`) but **agree at the optimum**: both reach 120 at `w = 29` |
| 6 | **no difference at all** through `k = 60` |

If "weight `<= 2` suffices" could be *proved* at `n = 6`, the search out-degree
would drop from 719 to 3. That would not rescue the `w = 146` computation
(§9 gives its cost as 10^22 CPU-hours) but it is the single cleanest structural
conjecture this campaign has produced. Call it **OQ-9**.

---

## 8.55 The wall, measured directly on the decision problem [V]

The literature's cost estimate for reaching `w = 146` extrapolates the
*Chaffin* (max-perms) computation. The **decision** problem is a different and
much tighter search — "is there a full 720-cover with waste `<= w`?" — because
the arc bound (D2 in `src/decide.c`) applies only when everything must be
covered. At the root `A = 120`, so the arc bound already forces
`remaining waste >= 119`; the search's only freedom is the **slack**
`w - 119`. So slack, not `w`, is the true difficulty parameter.

Measured with `./bin_decide 6 w --table runs/table_n6.txt`:

| slack | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| waste | 119 | 120 | 121 | 122 | 123 |
| DFS nodes | 30 | 1,337 | 59,927 | 2,580,642 | 107,351,692 |
| ratio | — | 44.6x | 44.8x | 43.1x | 41.6x |

**A strikingly clean ×42–45 per unit of slack.** Projecting at ×42:

| target | slack | projected nodes | cost at 4.5e5 nodes/s |
|---|---|---|---|
| `w = 142` (would give `a(6) >= 868`) | 23 | ~10^38.9 | ~10^24.7 core-years |
| `w = 146` (decides whether 871 exists) | 27 | ~10^45.4 | ~10^31.2 core-years |

This is an independent confirmation of the wall, from this repo's own code and
its strongest available prune, and it is *worse* than the literature's figure.
A 10^9-fold speedup — hardware, parallelism, and algorithm combined — buys
**five** units of slack. **The direct decision route is closed, definitively.**

---

## 8.6 Audit of the Raudvere Lean 4 proof of `a(6) >= 868` — foundations pass [V]

Repo `urdvr/superperm-coeff2` (single commit, 2026-07-17), Lean 4.31.0, 7,340
lines. The claim is `S(n) >= HPV(n) + ceil(((n-3)! - 1)/(2n-1))`, giving
**868 at n = 6**. Nobody had audited it. A "fully AI-generated" machine-checked
proof fails most plausibly not by a broken proof step — Lean catches those — but
by **formalising a statement that is not the intended theorem**. So the audit
starts at the definitions.

**Checked and correct:**

| object | Lean | verdict |
|---|---|---|
| `IsPermWord n w` | `w.Nodup ∧ w.toFinset = Finset.Icc 1 n` | correct: distinct symbols whose set is exactly `{1..n}`; length `n` follows |
| `IsSuperperm n w` | `∀ v, IsPermWord n v → v <:+: w` | correct: every permutation word is a contiguous infix |
| `S n` | `sInf {m \| ∃ w, IsSuperperm n w ∧ w.length = m}` | correct, **and the nonemptiness obligation is discharged** via `trivialSuperperm`. This matters: `Nat.sInf ∅ = 0`, so an empty set would make the theorem *unprovable*, not vacuously true — the failure mode is safe in the right direction |
| `wt n u v` | `sInf {d \| 1 ≤ d ∧ d ≤ n ∧ u.drop d = v.take (n-d)}` | correct: least `d` with the suffix/prefix match, i.e. `n - overlap`. Set is nonempty since `d = n` always works, so `wt <= n` |
| `HPV n` | `n! + (n-1)! + (n-2)! + n - 3` | correct; the truncated ℕ subtraction is harmless for `n >= 3` |
| main claim | `intromain_points : ... ∧ HPV 6 + 1 ≤ S 6 ∧ ...` | `HPV(6) = 867`, so this is exactly `868 <= a(6)` |

**The bridge `lam_le_S : Lam n <= S n` is correctly proved.** This is the
delicate step — it turns a bound on covering walks in the *proper* overlap graph
into a bound on strings, and it is the same reduction as our Claim 2.3. Their
`superperm_gives_walk` collects the sorted positions of permutation-windows in
`w`, and glues proper paths between consecutive windows using
`wt_le_pos_gap` (weight `<=` positional gap). Critically it routes through
`exists_proper_path` rather than assuming consecutive windows are joined by a
single proper edge — which is exactly the trap the recon flagged (an improper
edge must be replaced by a multi-step proper path of equal total weight). They
also prove `lam_eq_S` in both directions.

**Proof hygiene:** no `sorry`, no `native_decide`, no custom `axiom`, no
`implemented_by`/`unsafe`. (Consistent with Miles Gould's independent
reproduction of the build and axiom check.)

**NOT audited, and this is the bulk of it:** the ~3,300 lines of §3–§5
combinatorics — the charge/break/orbit machinery (`Charges.lean`, `Breaks.lean`,
`Loops.lean`, and most of `Statements.lean`) that actually derives the bound.
The foundations being right does **not** make the theorem right; it only means
that *if* the internal argument is sound, the conclusion is about the object we
care about.

### 8.6.1 The n = 6 claim reduces to a single instance [V]

`pointvalues` derives the `n = 6` number as `criterion 6 _ 0 (by decide)` — the
**`k = 0` instance** of the criterion. So the whole `a(6) >= 868` claim rests on
`criterion n hn 0`; the elaborate `k`-machinery only matters for `n >= 7`. At
`n = 6` the criterion condition is `(n-2) < (n-2)!`, i.e. `4 < 24`.

### 8.6.2 Falsification test: the formula vs all known upper bounds [V]

The claimed bound is `S(n) >= HPV(n) + ceil(((n-3)! - 1)/(2n-1))`. If it ever
exceeded a known upper bound, the proof would be **wrong**. Checked `n = 5..11`
against known records (`n <= 7`) and the Egan-type construction above that:

| n | HPV(n) | claimed LB | gain | known/constructed UB | |
|---|---|---|---|---|---|
| 5 | 152 | **153** | 1 | **153** | tight, zero margin |
| 6 | 867 | 868 | 1 | 872 | ok |
| 7 | 5884 | 5886 | 2 | 5906 | ok |
| 8 | 46085 | 46093 | 8 | 46205 | ok |
| 9 | 408246 | 408289 | 43 | 408966 | ok |
| 10 | 4032007 | 4032273 | 266 | 4037047 | ok |
| 11 | 43908488 | 43910408 | 1920 | 43948808 | ok |

**No contradiction anywhere, and `n = 5` is exactly tight.** This is the
strongest available consistency signal: `n = 5` is the only `n` where the truth
is known *and* the problem is nontrivial, the formula lands on it exactly with
**zero margin**, and `k = 1` correctly *fails* the criterion there — so the
machinery does not claim the false `S(5) >= 154`. An off-by-one that made the
argument too strong would show up at `n = 5` first, and it does not.

### 8.6.3 The proof skeleton, verified by hand [V]

The statistics (`Coeff2/Loops.lean`) are

```
p(W) = distinct permutations visited
c(W) = cyclic classes completed strictly before the final vertex
v(W) = marked 2-loops entered
e(W) = wt(W) + 2 - (p + c + v)          "weight defect"
r(W) = c(W) - ((n-1)! - 1)              "cyclic-class surplus"
l(W) = v(W) - (n-2)!                    "marked-2-loop surplus"
```

and `excess_identity` states `len(W) = HPV(n) + e + r + l` for covering `W`.

**I re-derived this by hand and it is exact.** For a covering walk `p = n!`, so

```
wt = e - 2 + p + c + v = e - 2 + n! + (r + (n-1)! - 1) + (l + (n-2)!)
len = n + wt = n! + (n-1)! + (n-2)! + n - 3 + e + r + l = HPV(n) + e + r + l.   QED
```

In Lean this step is pure algebra (`push_cast; ring` on top of
`covering_pStat`), so nothing can hide in it. The whole proof therefore reduces
to:

- `e >= 0`, `r >= 0`, `l >= 0`  ==>  `len >= HPV(n)` — **this is the 867 bound**;
- the `+1`: `twoparam`/`corner_reduction` show `e + l <= k` is impossible under
  the criterion. **At `k = 0` that is exactly: `e = l = 0` is impossible.**

**This architecture maps one-to-one onto the independent derivation in §8.2 of
this document**, which was written before reading any of their code:

| their object | our §8.2 object | value at n = 6 |
|---|---|---|
| `r >= 0`, i.e. `c >= (n-1)! - 1` | every 1-cycle needs a run: `R >= 120`, so `>= 119` separators | 119 |
| `l >= 0`, i.e. `v >= (n-2)!` | `h`-orbits cap chains at 5 full 1-cycles, so `>= ceil(120/5) = 24` chains, `>= 23` separators of cost `>= 2` | +23 |
| `len >= HPV` | `waste >= 96 + 46 = 142` | 867 |
| `k = 0` corner: `e = l = 0` impossible | **our C2 search: the 24 chains cannot be linked** | 868 |

So their `k = 0` contradiction and our C2 computation are proving *the same
statement by different means* — ours by explicit search over chain linkings
(conditional on `R = 120`, i.e. on `e = 0`), theirs unconditionally. **Two
independent routes agree both on 867 and on the tight case failing.**

**Verdict: no defect found, and the skeleton is independently corroborated.**
Audited: the definitions, the string-to-walk bridge, the excess identity (by
hand), the reduction of `n = 6` to `k = 0`, the numerical calibration against
every known value (tight at `n = 5`), and proof hygiene.

### 8.6.4 The 867 bound verified end-to-end, and OQ-2 fully resolved [V]

Tracing the dependencies, the whole HPV bound rests on exactly four inputs:

```
p = n!                              covering_pStat
c >= (n-1)! - 1  = 119              covering_cStat   (all rotation classes but the last vertex's)
v >= (n-2)!      = 24               covering_loops_lower
p + c + v <= wt + 2                 hpv_monovariant
=> wt >= 720 + 119 + 24 - 2 = 861,  len = 6 + 861 = 867.
```

**That arithmetic is exact and I have checked all three lower bounds against my
own code.** The third one is the interesting case. Their `covering_loops_lower`
argues that the `V(L)` of the entered marked loops cover all `n!` permutations,
so `v >= n!/|V(L)|`, and

```
V n L = { sigma | IsPermWord n sigma AND rotClass (sigma.erase L.1) = L.2 }
```

i.e. a **marked loop is a pair (distinguished symbol, rotation class of the
remaining n-1 symbols)**. Computed here for `n = 6`:

| quantity | computed | their formula |
|---|---|---|
| number of marked loops | **144** | `n * (n-2)! = 6 * 24` |
| `\|V(L)\|`, every L | **30** | `n(n-1) = 6 * 5` |
| resulting bound | `720/30 = 24` | `(n-2)! = 24` |

And the decisive check: **the 144 sets `V(L)` are set-for-set IDENTICAL to the
144 `h`-orbits of §8.2** (verified by direct comparison of the permutation sets —
`orb_perm_sets == their` returns `True`). Our `h`-orbit structure, derived from
the weight-2 chain analysis with no knowledge of their code, *is* their marked
2-loop structure.

**This fully resolves OQ-2.** The object the folklore calls a "2-cycle" is the
marked loop: indexed by (marked symbol, rotation class of the rest), so there are
`n(n-2)! = 144` of them, each containing `n(n-1) = 30` permutations `= 5` full
1-cycles, and each permutation lies in `n = 6` of them. It is a **6-fold covering
design, not a partition** — and the `(n-2)! = 24` in the HPV formula is the
covering number `n!/|V(L)| = 720/30`, exactly as §8.2 concluded.

**Still unaudited — and now precisely localised to two lemmas:**

1. `hpv_monovariant : p + c + v <= wt + 2`, via `monovariant_of_pos` and the
   per-edge `defect_nonneg : 0 <= wt(edge) - (dp + dc + dv)` summed by
   `defect_sum`. This is the per-edge accounting and it carries the whole 867
   bound.
2. `twoparam`/`corner_reduction`: the `+1`, i.e. that `e + l <= k` is impossible
   under the criterion; at `k = 0`, that `e = l = 0` cannot happen.

Everything else in the chain is now verified.

### 8.6.5 Both remaining lemmas stress-tested against ground truth [V]

`src/hpv_defect.py` reimplements their accounting from scratch — `wt`,
`overlapWord`, `Improper`/`ProperStep`, `rotClass`, `genLoop`, `activeLoop`,
`pStat`, `cStat` (with the load-bearing `dropLast` convention), `vStat`, and the
per-edge `defect` — sharing no code with Lean or with our own search.

**Lemma 1 (`defect_nonneg`, which carries all of 867).** Tested at `n = 4` over
**every** proper walk of 6 vertices plus long random walks: **1,419,176 walks /
7,275,880 edges, zero violations** of either `defect >= 0` or the global
monovariant `p + c + v <= wt + 2`. (Proper out-degree at `n = 4` is 9.)

**Lemma 2 (`twoparam` at `k = 0`: for `n >= 5`, `e + l >= 1`) — checked against
the actual minimal superpermutations**, where the truth is known:

| n | witness | a(n) vs HPV(n) | p | c | v | e | r | l | **e+l** | identity |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | the minimal 33 | `33 = HPV(4)` | 24 | 5 | 2 | 0 | 0 | 0 | **0** | exact |
| 5 | our solver's 153 | `153 = HPV(5)+1` | 120 | 23 | 6 | 1 | 0 | 0 | **1** | exact |
| 6 | our 873 | `873 = HPV(6)+6` | 720 | 119 | 24 | 6 | 0 | 0 | 6 | exact |

Three things fall out, and together they are the sharpest calibration available:

1. **The excess identity `len = HPV + e + r + l` holds exactly on all three real
   witnesses**, and `e, r, l >= 0` throughout.
2. **At `n = 4` the tight case `e = l = 0` is genuinely achieved** — consistent
   with `a(4) = HPV(4) = 33` and with `n >= 5` being a *necessary* hypothesis of
   the criterion. Our C2 search independently reports SAT at `n = 4`.
3. **At `n = 5` the optimum has `e + l = 1` exactly** — so the `k = 0` claim
   (`e + l >= 1` for `n >= 5`) is **tight, not loose**, at the one `n` where the
   answer is known. Our C2 search independently reports UNSAT at `n = 5`.

A `twoparam` that was too strong would have to fail at `n = 4`, where the truth
is `e + l = 0`; it is correctly excluded there by hypothesis. One that was too
weak could not reach 153 at `n = 5`. It threads both.

Also note `c = 119` and `v = 24` **exactly** in the `n = 6` witness: the two
covering bounds of §8.6.4 are attained, so `r = l = 0` in real solutions and all
the slack sits in `e`.

**Verdict: no defect found anywhere, after auditing the definitions, the bridge,
the identity (by hand), the 867 arithmetic end-to-end, the marked-loop structure
(proved identical to our own), and both remaining lemmas against ground truth and
7.3M edges.** Confidence in `a(6) >= 868` is high. **It is still not a proof
verification** — the Lean *proofs* of `defect_nonneg` and `twoparam` remain
unread, and empirical testing at `n = 4, 5` cannot rule out an error that only
bites at `n >= 6`.

---

## 8.7 The defect algebra, and a witness search built on it [V]

**Methodological correction.** Earlier sections measured the cost of the
*nonexistence* half (no 871) at 10^24-10^31 core-years and treated the problem as
closed. That conflated two halves with completely different character. The
**witness** half — exhibit one 871-character string — is verified by a
millisecond substring scan. The July 2026 Jacobian-conjecture counterexample is
the reference point: a 216-character object, found with AI assistance, checked by
hand in a day. Nothing in the 10^24 figure bears on that half, and the searches
tried in §8 of OPS.md (generic Or-opt annealing, random DFS restarts) were far
too weak to license any conclusion.

### 8.7.1 Every move's defect, in closed form [V]

From `defect = w - (dp + dc + dv)` with `dp = 1` on a simple path:

```
d = w - 1 - dc - dv
```

- **`w = 1`: `d = 0` always.** The weight-1 successor lies in the *same* 1-cycle;
  if the current vertex had completed that cycle the successor would already be
  visited, so `dc = 0` is forced, and `dv = 0` (the active loop is unchanged and
  already entered). This is why `negdefects` never fires.
- **`w = 2`: `d = 1 - dc - dv`.** A defect-free weight-2 move must *either*
  complete the 1-cycle it is leaving (`dc = 1`) *or* enter a fresh marked loop
  (`dv = 1`).
- **`w >= 3`: `d >= w - 3`**, so weight-4 and up cost at least one defect each.

Since `length = HPV(6) + e + r + l = 867 + e + r + l` and every `defect >= 0`,
**a target length `L` caps the total defect at `L - 867`**: four units for 871,
five for 872, across all 719 edges. That is a far stronger handle than waste.

**Consequence for search order.** Candidates must be ordered by **defect, not by
weight** — a weight-3 move that both completes a class and enters a fresh loop
has `d = 0` and beats a weight-2 move that does neither (`d = 1`). An ordinary
shortest-path/TSP search orders by weight and gets this backwards. This is the
concrete respect in which `src/hpvsearch.c` differs from every search tried here
before, and from the TSP/kernel heuristics used historically.

### 8.7.2 Calibration [V]

`src/hpvsearch.c`, prune = `cum_defect + max(0, c - 119) + max(0, v - 24) <= L - HPV`:

| n | target | truth | result | nodes |
|---|---|---|---|---|
| 4 | 33 `= HPV(4)` | exists | **FOUND** | **24** (zero backtracking) |
| 4 | 32 | below HPV | correctly rejected | — |
| 5 | 152 `= HPV(5)` | none (`a(5)=153`) | **NONE** | 4.7e7 |
| 5 | 153 | exists | **FOUND** | **120** (zero backtracking) |
| 6 | 873 | exists | **FOUND** | **720** (zero backtracking, 2 ms) |
| 6 | 872 | exists (record) | not yet found | >2e8 |

`negdefects = 0` in every run — a further independent check of `defect >= 0`.

The zero-backtracking hits are the striking part: when the target is `HPV + small`
the constraint is rigid enough that a defect-ordered descent walks straight to a
witness. The bug that had to be fixed first was the **`dropLast` off-by-one**:
`dc` for the edge *leaving* vertex `i` is 1 exactly when vertex `i` completed its
1-cycle, not vertex `i+1`. Getting it wrong silently breaks `defect >= 0` and made
the n=4 case report NONE. That is precisely the convention their Lean source flags
as "load-bearing" — independent confirmation that it matters.

### 8.7.3 Why the permutation-level search stalls at 872 [V]

`d = 0` moves are almost forced, so the search wastes its whole budget
re-walking forced prefixes. The complete list of defect-free moves of weight
`>= 2` is:

| case | w | dc | dv | meaning |
|---|---|---|---|---|
| (a) | 2 | 1 | 0 | the unique `h`-edge, taken right after completing a 1-cycle |
| (b) | 2 | 0 | 1 | **leaving a 1-cycle early** into a *fresh* marked loop |
| (c) | 3 | 1 | 1 | a chain transition that both completes and enters fresh |

Within a chain the `h`-map preserves the marked loop (§8.6.4: `h`-orbits *are*
the `V(L)`), so `dv = 0` and every move is free; when the orbit closes up the
`h`-edge would revisit, forcing case (c).

**A tempting overclaim, and why it is false.** It looks like a defect-0 cover
must be "24 chains of 5 full 1-cycles linked by weight-3 edges" — i.e. exactly
the configuration our C2 search refutes — which would make `a(6) >= 868`
*unconditional*. **Case (b) kills that**: a defect-0 walk may leave a 1-cycle
early, provided it lands in a fresh marked loop. So `R = 120` is not forced, C2
does not become unconditional, and the gap of §8.4 stays open.

**But the defect algebra tightens §8.4 sharply.** With `l = 0` exactly `(n-2)! =
24` marked loops are entered, so **at most 23 moves in the entire walk can have
`dv = 1`.** Cases (b) and (c) both require `dv = 1`, hence

```
#(early exits) + #(chain transitions)  <=  23.
```

That is a hard structural cap, and it is what turns the `R > 120` analysis into a
*small finite* case check rather than an open-ended one. **This is now the most
concrete route to an unconditional `a(6) >= 868` that this campaign has found**,
and it is a reading/search task at the chain level, not a compute task.

**Consequence for the witness search.** Because defect-0 moves are forced, the
genuine degrees of freedom are just *where* the ~24 transitions and few
deviations go — a tiny space. `hpvsearch.c` explores in permutation order and
therefore cannot exploit this; the 2e8 nodes it spends on target 872 go into
re-walking forced prefixes. **The right level is the chain structure
(`chains.py`) with a small defect budget** — not more CPU.

### 8.7.4 `defect >= 0` for simple paths — PROVED here [V]

This was the last unproved input. It is the crux lemma of the Raudvere proof
(`defect_nonneg`, which via `defect_sum` and the monovariant carries the whole
867 bound). Proof, self-contained:

**Lemma.** `dc, dv ∈ {0,1}`. A new vertex lies in exactly one 1-cycle, so it can
newly complete only its own rotation class; and one extra vertex adds at most one
new `activeLoop` value.

**Key identity [V]** (checked for all `n! ` permutations at `n = 4,5,6`):

```
genLoop(tau2(v)) = genLoop(shift(v))      for every permutation v.
```

*Proof.* Write `v = (b0,b1,b2,b3,b4,b5)`. Then `shift(v) = (b1,b2,b3,b4,b5,b0)`
and `tau2(v) = (b2,b3,b4,b5,b1,b0)`. Both end in `b0`, so both markers are `b0`.
The remaining words are `(b1,b2,b3,b4,b5)` and `(b2,b3,b4,b5,b1)` — the second is
a left rotation of the first, hence the same rotation class. ∎

**Theorem.** On a simple path, every edge has `defect >= 0`.

*Proof.* `d = w - 1 - dc - dv >= w - 3`, so `d >= 0` whenever `w >= 3`.

*Case `w = 1`.* The move goes to `shift(v)`. If `dc = 1` then `v` completed its
1-cycle `C`, so `shift(v) ∈ C` is already visited and the move does not exist;
hence `dc = 0`. A weight-1 edge keeps the active loop, which is already entered,
so `dv = 0`. Thus `d = 0`.

*Case `w = 2`.* `d = 1 - dc - dv`, so `d < 0` forces `dc = dv = 1`. Assume
`dc = 1`, i.e. `v` completed `C`. The two weight-2 successors are `shift^2(v) ∈ C`
— visited, since `C` is complete, so unavailable — and `tau2(v)`. So the move is
to `tau2(v)`. Because `C` is complete, `shift(v)` is visited. The *only* weight-1
edge into `shift(v)` originates at `v`; on a simple path `v` occurs once and we
are leaving it by a weight-2 edge, so that edge is never traversed. Hence
`shift(v)` was either the walk's first vertex or was entered by an edge of weight
`>= 2` — in both cases the active loop was set to `genLoop(shift(v))`, so that
marked loop has been entered. By the identity, `genLoop(tau2(v)) =
genLoop(shift(v))`, which is therefore **not** fresh, so `dv = 0` and `d = 0`. ∎

*Empirical corroboration before the proof was found:* 1.42 M walks / 7.28 M edges
at `n = 4` (exhaustive to depth 6 plus long random walks), and 60 M nodes each at
`n = 4, 5, 6` with all pruning disabled (`./bin_huntneg <n> 99999 --huntneg`) —
**zero violations** in every run.

**Why this matters.** It removes the soundness caveat from the defect-0 search.
The three inputs to `length = 867 + e + r + l` are now all established *in this
repo, independently of the Lean development*:

| input | status |
|---|---|
| R1, simple paths suffice | proved, §3.1 |
| `r >= 0` (`c >= 119`) | verified, §8.6.4 |
| `l >= 0` (`v >= 24`, via `\|V(L)\| = 30`) | verified, §8.6.4 |
| `e >= 0` (per-edge `defect >= 0`) | **proved here, §8.7.4** |

Consequently a terminating `NONE` from `./bin_hpvsearch2 6 867` (defect budget 0)
is a **sound, unconditional proof that `a(6) >= 868`** — no longer contingent on
an unaudited Lean lemma. That search is running; it is the whole ballgame for the
868 rung. (Caveat on scope: the proof above uses simplicity of the path, so it
covers `Lam`/`S` via R1 but is *not* the general-walk statement their
`defect_nonneg` asserts.)

**Soundness discipline for the witness side.** For *finding* short
superpermutations the same prune is used, and there a wrong prune could only lose
solutions, never invent them; every hit is re-verified from the raw string by
`src/verify.py`. A "no witness" outcome from a *node-capped* run proves nothing.

---

## 8.8 The `l > 0` regime — a counting framework [V]

**`PROOF_868.md` has NO gap.** `l >= 1` already gives `length >= 867 + 1 = 868`
directly from the identity plus `e, r >= 0` — no structure needed. Its Steps 1-6
treat only the *tight* case `e = r = l = 0`, which is all they have to. Earlier
wording here ("covers `l = 0` only") wrongly suggested a hole in the theorem.
**`l > 0` is a 869 problem, not an 868 problem.** This section makes it tractable.

**Claim 8.8.1 [V] (loop-visits are arcs).** `activeLoop` is reset at **every**
edge of weight `>= 2` and preserved by weight-1 edges, and weight-1 edges are
rotations inside a single 1-cycle. Hence a maximal stretch with a fixed
`activeLoop` is exactly an **arc inside one 1-cycle**, and

```
phi(sigma) := the loop active when sigma was visited = genLoop(first vertex of sigma's arc).
```

So loop-visits, arcs and runs are the same objects, and
`v = #{ distinct genLoop over arc starting vertices }`.

**Counting.** Let the target be `length = 867 + delta`, so `waste = 142 + delta`,
and let `R` be the number of arcs. Inter-arc edges number `R - 1` and all have
weight `>= 2`; weight-1 edges force `dc = dv = 0` (§8.7.4). Therefore

```
sum over inter-arc edges of (w - 1) = 142 + delta
sum dc = c = 119 + r          sum dv = v - 1 = 23 + l
R - 1 <= 142 + delta,   i.e.   120 <= R <= 143 + delta.
```

### The case `delta = 1`, `l = 1` (hence `e = r = 0`)

`e = 0` forces every edge defect to vanish, so every inter-arc edge has
`w ∈ {2,3}` with `(dc,dv) = (1,0)` or `(0,1)` at `w = 2`, and `(1,1)` at `w = 3`.
Writing `b = #(w=3)`, `a0 = #(w=2, dc=1)` (the `h`-continuations) and
`a1 = #(w=2, dv=1)` (early exits into a fresh loop), the three sums give a
**unique solution for each `R`**:

**CORRECTION (2026-07-25).** An early exit has TWO flavours, not one. From a vertex
`y` whose 1-cycle is incomplete, *both* weight-2 moves carry the signature
`(w,dc,dv) = (2,0,1)`: the `tau2(y)` exit **and** the *improper* skip `shift^2(y)`,
which stays in the same 1-cycle but jumps over `shift(y)`. Improper edges are legal
in the simple-path model (§8.9.2), so the skip flavour must be searched. The text
here previously mentioned only `tau2`. A skip forces `k_C >= 3`, hence consumes at
least 2 units of the `5l` budget of Claim 8.8.3.

```
b = 144 - R,      a0 = R - 25,      a1 = R - 120
```

so `120 <= R <= 144` — exactly **25 sub-cases**, each fully determined.

| R | 120 | 121 | 125 | 130 | 144 |
|---|---|---|---|---|---|
| `w=3` links `b` | 24 | 23 | 19 | 14 | 0 |
| `h`-edges `a0` | 95 | 96 | 100 | 105 | 119 |
| early exits `a1` | 0 | 1 | 5 | 10 | 24 |

**`R = 120` is a C2-sized search.** All arcs are full, so all 120 1-cycles are
traversed whole; there are 25 orbit-visits joined by 24 weight-3 links, and the 25
(possibly partial) `h`-orbits must **partition** the 120 1-cycles with block sizes
`t_i <= 5` summing to 120 — a deficiency of exactly 5. That is the same shape as
C2 with 25 blocks instead of 24.

`R = 121..144` add `a1 = R - 120` early exits, each splitting one 1-cycle.

**So `l = 1` is 25 structured, finite sub-cases — not an open-ended search.**
This is the concrete route to `a(6) >= 869`, together with the `e = 1` shapes of
§8.7 (two of them: `B = 24` with one weight-4 link, or `B = 25` with one weight-3
revisit link) and the elimination of `r = 1` below.

**Claim 8.8.2 [V] (`r == 0` ALWAYS — stronger than what was here before).** For
*any* covering simple path `v_1..v_m`: every vertex except `v_m` occurs strictly
before position `m`, so every rotation class other than `class(v_m)` is completed
strictly before the final vertex; and `class(v_m)` is not, because `v_m` occurs
only at position `m`. Hence `c = 119` exactly and `r = 0`, unconditionally — no
appeal to `l = 0` or to rigidity needed. Confirmed by the measured `c` on all four
real witnesses (5 / 23 / 119 / 119 in §8.6.5 and §8.9).

So `length = 867 + e + l`, and **`delta = 1` is exactly `(e,l) ∈ {(1,0),(0,1)}`**.
(Raudvere needs `r >= 0` machinery only because his walks may revisit; ours cannot.)

**Claim 8.8.3 [V, INDEPENDENTLY PROVED — stronger form] (the SPLIT TAX).**

A clean-room derivation (2026-07-25, `brief2_foundations/SPLIT_TAX.md`) proves
`R <= (n-1)v` for **every simple path**, with **no covering hypothesis** — strictly
stronger than the version below, which assumed covering. Its argument: let
`A = {0} u {i > 0 : wt(x_{i-1}, x_i) >= 2}` be the arc-start indices, so `R = |A|`
(single-vertex arcs included). For a marked loop `L = (alpha, K)`, `genLoop(sigma) = L`
iff `sigma = u alpha` with `u` a cyclic rotation in `K`; since `u` has `n-1` **distinct**
symbols its rotation orbit is **free**, so `|G(L)| = n-1` exactly. The active loop at the
arc starting at `x_i` is `genLoop(x_i)`, so `E = {genLoop(x_i) : i in A}` and `v = |E|`;
arc starts are distinct on a simple path, so partitioning them by generator loop gives
`R = sum_{L in E} |{i in A : x_i in G(L)}| <= sum_{L in E} |G(L)| = (n-1)v`. ∎

This closes risk C1 (see OPS.md §1): the tax is no longer a single point of failure
shared by all engines. Our original derivation follows.

**Original form (assumes covering):** Every arc
starts either at the path's first vertex or at the target `z` of a weight-`>=2`
edge, where `activeLoop := genLoop(z)` — so **every arc start is a generator of an
entered loop.** Arc starts are distinct (simplicity), and each marked loop has
exactly `n-1 = 5` generators (one per 1-cycle of its block, namely the member
ending in the marker). Therefore `R <= (n-1)v`, i.e.

```
s := R - 120  <=  5 * l.
```

*Localized form:* the `k_C` arcs of one 1-cycle `C` start at distinct vertices of
`C`, whose genLoops are `k_C` distinct entered loops all containing `C`; so
`k_C <= mu(C)` and `sum_C (mu(C) - 1) = 5v - 120 = 5l`. **Only shared 1-cycles can
be split, and the total split budget is `5l`.**

Two consequences. At `l = 0` it forces `s = 0` — a **one-line** replacement for
Steps 1-5 of PROOF_868 as far as *search* is concerned. And at `delta = 1` it cuts
the split-arc census from `R ∈ [120,144]` (25 sub-cases) to **`R ∈ [120,125]`, at
most 5 early exits.**

**WARNING — early exits cannot be eliminated by counting, and must not be.** At
`n = 5`, **6 of the 8 minimal 153-superpermutations** have `(e,l) = (0,1)` with the
split tax *saturated* (`s = 4 = (n-1)l`). Any argument that "cleanly eliminates"
early exits would therefore prove the false statement `a(5) >= 154`.
`check_full_arcs` sees only 2 of those 8, so it is **not** a complete `delta = 1`
search — the split-arc case is where most optima live (cf. §8.9.1).

**Status:** framework derived and checked, searches not yet run. Tracked as OQ-10.

---

## 8.9.2 Model note: improper edges are legal here [V]

Raudvere works with *proper walks that may revisit*, deleting improper edges by
rerouting through revisits. This campaign works with **simple paths in which
improper edges are allowed** — the R1 shortcut of a covering walk can traverse an
improper edge (e.g. the skip `y -> shift^2(y)`), and the shortcut path's local
realization differs from the original string. The statistics see only the vertex
sequence, so nothing breaks; but **any lemma transplanted from their properness
framework must be re-proved path-side**, and conversely their `r >= 0` machinery is
dead weight here (Claim 8.8.2). Fable's audit exhaustively tested this corner:
4,261,555 raw-graph edges at `n = 4` including 462 of the critical
`w=2 & dc=1` pattern — zero defect violations.

---

## 8.9 SATURATION: there is no fourth statistic — 867 is the ceiling of this frame [V]

The most valuable thing a new statistic could do is raise the *base* bound 867
with no search at all. **That is now provably impossible.**

**Houston's 872 is in the repo** (`data/houston_872_raw.txt`, independently
verified: length 872, genuine superpermutation, waste 147, nothing missing). Read
as a walk it is a **simple** 720-vertex path, and:

```
p = 720   c = 119   v = 29      wt = 866
p + c + v = 868 = wt + 2        <- the monovariant is TIGHT
(e, r, l) = (0, 0, 5)           length = 867 + 0 + 0 + 5 = 872
per-edge defects over all 719 edges:  {0: 719}      <- EVERY edge is tight
```

**Saturation theorem.** Suppose `u` is any fourth counting statistic with
per-edge increments `du >= 0`, a strengthened per-edge inequality
`w >= dp + dc + dv + du`, a covering floor `u >= F`, and at most one unit of
start credit. Summing along Houston's path telescopes to

```
F - 1  <=  sum(du)  <=  e(Houston)  =  0,     hence  F <= 1:  ZERO gain.
```

Verified with this repo's own accounting code, not the reporter's.

Robustness of the obstruction:
- the **reversed** walk is also all-tight, killing backward-defined statistics;
- relabel-invariance kills relabeled variants;
- allowing `du < 0` on some edges changes nothing — the sum still telescopes;
- a *uniform* fourth statistic with floor `(n-3)!` would give
  `a(7) >= 5884 + 23 = 5907`, contradicting Egan's published 5906. So it fails
  for reasons independent of `n = 6`.

**The one structurally plausible candidate, tested and dead.** Level-3 marked
loops `genLoop3(s) = ({last two symbols}, rotClass of the rest)`: 90 classes at
`n = 6`, `|V3| = n(n-1)(n-2) = 120`, `V(L) ⊆ V3`, and covering holds on every
witness — so the floor `(n-3)! = 6` is *sound* and would give 872 outright **if it
were chargeable per edge.** It is not: the strengthened inequality fails on the
true optima at every `n` (n=4 optimum: 2 violations; the 153: 6; the 873: 24;
Houston: 74). The leak is **not** the weight-3 chain links (0/3 fresh on Houston)
but the **h-edges** (55/116 enter a fresh 3-class at zero slack) and the **early
exits** (19/25).

**Consequence for the whole campaign.** `867` is the final output of the per-edge
additive frame; all remaining content is the **joint impossibility of small-excess
strata** — exactly the rung ladder (PROOF_868 for excess 0, then excess 1 → 869,
and so on). This is also the precise reason Raudvere's gain is
`ceil(((n-3)!-1)/(2n-1))` rather than `(n-3)!-1`: three-level structure cannot be
charged per edge at all, only per stratum. **Anyone claiming an accounting
shortcut now has an error locatable in seconds against Houston's edge list.**

### 8.9.1 Where the real optima live [V]

A census of 1,060 length-872 witnesses: **always `r = 0`, always `e + l = 5`, with
`l ∈ {3,4,5}`, and none symmetric.** Houston's has `l = 5`. So genuine optima are
**early-exit-rich (`l`-heavy)** — the opposite corner from the rigid `l = 0` world
of PROOF_868. Mildly encouraging for the `delta = 1` rung: excess 1 is far from
the `l = 3..5` region where solutions actually sit.

---

## 8.11 The incidence decomposition `e = beta + eta` [V]

*Reconstructed 2026-07-25 after a concurrent-write clobber; canonical source is the
docstring of `src/incidence.py`, which was untouched.*

For a covering simple path decomposed into maximal weight-1 arcs, build the bipartite
**incidence graph `D(P)`**: left vertices the `(n-1)!` rotation classes, right vertices
the `v` entered marked loops, one edge per arc joining its class `C` to
`L = genLoop(first vertex of the arc)`. At most one edge per pair, since a marked loop
has a unique generator in each class it contains. With `kappa` components,

```
beta = |E| - |V| + kappa = s - v + kappa,     e = beta + eta,   beta, eta >= 0.
```

`beta` is a **cycle rank**, not a per-edge potential, so the saturation theorem of
§8.9 does not apply to it — that is the point. Let `t_H` count the maximal
weight-2 blocks occupied by component `H`, let `r_H` count its chronological
runs in the maximal-block word, and let `X` be the number of boundaries in
that word at which the component changes. Write `w_b` for the metric weight of
block boundary `b`. Then `eta` decomposes exactly, with no residual, as

```
eta_conn = sum (w_b - 3)       over component-changing block boundaries,
eta_int  = sum (w_b - 2)       over same-component block boundaries,
eta_rev  = sum_H (r_H - 1) = X - kappa + 1.
```

Separately, the internal-splice count is `J_int = sum_H (t_H - r_H)`.

**General component count** (with the `+Delta` term, `Delta = 5l - s` at `n=6`):

```
kappa = (n-2)! - (n-2)l + Delta + beta
```

Verified on every witness we hold; note all of them are **saturated** (`Delta = 0`),
which is exactly why an earlier draft dropped `+Delta` unnoticed.

**Empirical, from a 22,062-witness census:** `beta = 0` on *every* one. `D(P)` is a
forest in every known optimum; routing (`eta`), never topology, absorbs the excess.

## 8.12 The port theorem `Q^4 = 1` [SKETCH — not an audited proof]

*Reconstructed from `src/port_theorem.py` (untouched) after the same clobber.*
`Q(z) = z1 z2 z4 z5 z6 z3` fixes the first two symbols and rotates the last four, so
`Q^4 = id` with all orbits of size 4. Three finite lemmas, each verified exhaustively
by `src/port_theorem.py` (in the test suite):

- **L1 (skip).** `genLoop(y)` and `genLoop(shift(y))` share **exactly two** classes
  (720/720). If both loops are full this closes a 4-cycle in `D`, so **an improper
  skip cannot occur inside a full forest component.**
- **L2 (port).** Each oriented triple lies in exactly **6** marked loops (120 triples);
  the two sharing a marker are incidence-**disjoint**, all cross-marker pairs share
  `>= 1` class. Hence consecutive full components satisfy `z_{i+1} = Q(z_i)`.
- **L3 (four-wall).** After four full components the six candidate incoming loops
  overlap the used ones in exactly `{3,3,5,5,5,5}` classes (720/720), so a fresh
  component needs a loop omitting `>= 2` incidences.

Consequences (saturated case, `Delta = 0`): runs of full components have length
`<= 4`, so `kappa <= n-2` and `l >= (n-3)! - 1`. At `n = 6` that is `l >= 5`, killing
**saturated `(0,4)`** with no cover enumeration. Exactly tight on Houston's 872
(`l = 5`, `kappa = 4`, `s = 25 = 5l`), and it escapes `n = 5` for a named reason
(`l >= 1`, `kappa = 3 =` the period, which the six known `(0,1)` 153s realise).

**⚠ WHY THIS IS ONLY A SKETCH.** An adversarial audit could not break the arithmetic
but found gap **(G1): L2's `Q`-chain is verified only for single-loop STAR components.**
Once `s >= 1`, split classes merge loops into *multi-loop* full components — Houston's
own forest contains a **25-loop component**. *(Corrected 2026-07-28: this read "21-loop",
contradicting §8.22.3 and §8.26.1. Computed directly from the witness, Houston's component
loop-counts are `[25, 2, 1, 1]` over `v = 29` loops in `kappa = 4` components, consistent
with `l = v - 24 = 5`, `e = 0`, `delta = 5`. The figure is illustrative and the sketch's
argument is unaffected, but a wrong number in published mathematics is worth correcting.
Found by an agent cross-reading the sections.)* The recurrence is unproved there, which is
precisely the regime `s >= 1` creates. Closing (G1) would give a genuine second proof
of `a(6) >= 869`; until then the result rests on the computational route.

*Useful repair from the same audit:* the `Delta`-arithmetic does **not** need
`e = beta + eta` or the forest claim — `beta >= 0` alone gives the forced
`kappa >= 20 + Delta` — so §8.11 is not load-bearing for it.

**Also refuted:** the coarse component-Hall obstruction is not a universal theorem. A
saturated 28-loop forest cover exists whose component graph has a perfect matching and
a coarse Hamiltonian path, yet dies by `Q^4 = 1`. Pairwise compatibility discards the
coupling that one break state fixes both ports.

---

## 9. Facts established by the literature recon (2026-07-25)

Workflow `wf_ba4252be-799`: 6 scouts, 3 adversarial fact-checks (all three
returned **not refuted**), 1 synthesis.

- **The problem is genuinely open.** OEIS A180632 rev #137 (2025-11-05) still
  has no `a(6)`; A332090 rev #23 (2026-03-02) states "The smallest
  superpermutation for n = 6 is not yet known for sure."
- **`W(6,146) ∈ {718, 719, 720}`** — 718 is witnessed (2019); nothing has ever
  been excluded. `720` ⟺ an 871 exists. Neither established nor refuted.
- **The Chaffin frontier buys nothing on the lower bound.** `W(6,121) = 643`
  plus the Lipschitz step `W(n,w+1) <= W(n,w) + n` gives only `a(6) >= 859`,
  *below* the analytic 867. Roughly 10^8 CPU-hours of exhaustive search have
  contributed **zero** to the state of the art on the lower bound.
- **The 871-UNSAT wall, measured.** The distributed search's own timing table
  gives a cost growth of ×3.7–4.7 per waste level. Extrapolated to `w = 146`:
  **10^22–10^24 CPU-hours**, i.e. ~10^18 CPU-years. GPU clients (4–5×) buy half
  a level. This route is closed, permanently.
- **SAT is closed too, for a structural reason.** `tuzz/supersat` encodes
  "∃ superperm of length 871" in ≈40 M clauses; multiple solvers ran for days
  with no answer. The core is a **pigeonhole/cardinality** argument, and
  pigeonhole has exponential resolution lower bounds — plain CDCL *cannot*
  produce this proof at any size on any hardware.
- **Held–Karp bound on the 720-node ATSP = exactly 840**; the assignment-problem
  bound is 720 (attained by the weight-1 arcs alone). Both far below 867.
- **The symmetry group is exactly `S_6 × Z_2`** (relabelling × reversal) and is
  fully consumed by fixing the prefix `123456`. So R2 is the whole story, up to
  the factor 2 from reversal.
- **Never independently verified:** no second implementation had ever reproduced
  `W(6,w)`, and no proof certificate has ever existed for any superpermutation
  result. See §6.3.

### Resolved open questions

- **OQ-1 RESOLVED.** `n! + (n-1)! + (n-2)! + (n-3)! + n - 3` is Egan's
  **upper**-bound *construction*, not a lower bound. At `n = 6` it gives 873 —
  no gain over the classical 873, and beaten by 872. The sanity check in §5.3
  was the right instinct: it gives 5908 at `n = 7` where a 5906 is known, so it
  cannot be a lower bound. `src/superperm.py:egan_formula` renamed accordingly.
- **OQ-2 RESOLVED** (§8.2): the folklore "2-cycles partition the 1-cycles" is
  wrong for the natural map; the `(n-2)! = 24` is the covering number `120/5`.
- **OQ-3 RESOLVED** (§6.3): the published table is exact to `w = 121`. Our
  values agree exactly. **Nothing computed here so far is new** — it is a
  replication, which is itself the contribution.
- **OQ-4 RESOLVED.** The "no 871" claim is **not** established; no authoritative
  source records 871 as excluded.

### Still open

- **OQ-5** A sound relaxation `U(w) >= W(6,w)` with `U(142) <= 719`. Note the
  strategic point, which the recon reached independently: **a lower-bound proof
  does not need exact `W(6,w)` for `w = 122..141` — it needs only a valid upper
  bound.** Current best relaxation gives `W(6,142) <= 643 + 21*6 = 769`; we need
  `<= 719`, a shortfall of **50 permutations**. The true curve must average
  `(720-643)/26 = 2.96` new permutations per level over `w = 122..147`, while an
  871 needs `3.08` over `122..146`; recent measured increments are 3,4,4,5,5,4.
  **The whole open question is a 4% difference in the average slope of an
  untouched interval.**
- **OQ-6** Is the Raudvere Lean 4 proof of `a(6) >= 868` correct? Nobody has
  audited it. This is the single highest-value-per-hour item available.
- **OQ-7 RESOLVED** — yes; see [PROOF_868.md](PROOF_868.md).
- **OQ-8** Does a minimal superpermutation ever visit a permutation twice?
  (Open in its own right; our Claim 2.3 does **not** depend on it, because `wt`
  is metric.)

---

## 8.10 The upper-bound side: stratum exhaustions at 868-871

**Provenance: subagent-written. §8.10.1 is orchestrator-verified (see below); §8.10.2
onwards is [agent] and has NOT been independently re-run.**

Session 2026-07-25 (Task C).  Everything below is machine-checked in this repo;
witness-shaped outputs are re-verified by `src/verify.py`/`is_superpermutation`,
which share no code with the searches.

### 8.10.1 The l = 0 stratum is EMPTY up to length 871 [V]

`src/chain_excess.c` (bin_chain_excess): chain-level exhaustive search of the
l = 0 regime with excess budget `e <= delta`.  Soundness: PROOF_868 Steps 1-4
use only `l = 0` (not `e = 0`), so any l = 0 covering simple path is 120 full
1-cycle traversals joined by separators with dc = 1, d = w - 2 - dv; at most
24 blocks (h-orbits) entered, necessarily pairwise disjoint at completion.
Two extra sound prunes: eager pairwise-disjointness of entered blocks, and
`spent + #suspended <= delta` (a suspended block -- entered, unfinished, not
current -- can only be finished by a revisit link of defect >= 1).

| run | result | nodes |
|---|---|---|
| n=4 delta=0 | SAT, emits the true minimal 33 | 6 |
| n=5 delta=0 | UNSAT | 19 |
| n=5 delta=1 | SAT, emits census #1 (the (e,l)=(1,0) witness) | 24 |
| n=6 delta=0 | UNSAT (C2 re-derived) | 33 |
| n=6 delta=1 | UNSAT | 3,490 |
| n=6 delta=2 | UNSAT | 285,963 |
| n=6 delta=3 | UNSAT | 17,496,391 |
| n=6 delta=4 | **UNSAT** | 789,180,586 (75 s) |

**Theorem (computational).  No superpermutation of length <= 871 has l = 0.**

**[V] ORCHESTRATOR-VERIFIED 2026-07-25:** `./bin_chain_excess 6 4` reproduced
`UNSAT nodes=789180586` in 59.9 s exactly; controls at n=4/n=5 and n=6 delta=0..3 all
match; and cross-validated against the independent `bin_fast_excess`, which agrees on
every `l=0` verdict at delta=1,2,3 with *different* node counts (3,490/9,310;
285,963/626,520; 17,496,391/35,325,326).
Consequences: an 871 has l >= 1, i.e. (e,l) in {(3,1),(2,2),(1,3),(0,4)};
the (EBUD=1, LBUD=0) shape of the delta=1 sweep is subsumed (that shard family
is now redundant as proof, useful as cross-check); and `l >= 1` may be fed to
any exact search at targets <= 871 as an external floor (used below).

### 8.10.2 Symmetric 871s: theorems and exhaustions [V]

String symmetries = subgroups of S_6 x Z_2.  Two nontrivial families:
palindromic `s = pi(rev(s))` (pi forced to be an involution: a string covering
all 720 permutations determines its relabelling) and quasi-periodic
`s[T:] = rho(s[:-T])` (block structure, k = ord(rho), B = 720/k, all perm
orbits free).  `src/sym_tables.py` computes the arithmetic; `src/palin_arcs.c`
and `src/rho_arcs.c` are the exact defect-pruned searches.

**Fixed-point theorem (palindromes).**  If M = pi.rev fixes any permutation,
no pi-palindromic covering path exists (a fixed p would need two path
positions).  Kills pi of type (2,2,2) at n=6 (48 fixed perms) and (2,2,1) at
n=5 (8 fixed perms) outright.

**Seam parity (palindromes).**  L = 6 + 2*S_half + w_seam.  pi = id forces
w_seam = 5: **L odd — a plain palindrome can never have length 872, but 871
is permitted.**  So the census fact "none of the known 872s is symmetric" is
FORCED for pi = id and carries zero evidence against a palindromic 871.
pi = (ab): w_seam in {3,4,5,6}; pi = (ab)(cd): {1,...,6}: both parities.

**Seam-defect theorem (quasi-periods).**  The k-1 seams share one weight w
with L - 6 = k*S + (k-1)*w; each seam edge has defect >= w - 3.  At L = 871:
k=5 forces w=5, e >= 4*2 = 8 > 4: **dead**; k=6 forces w=5, e >= 10 > 4:
**dead** (independent of the earlier shiftdfs exhaustion of both order-6
classes).  Only k in {2,3,4} survive arithmetic.

**Loop-orbit divisibility (quasi-periods).**  Entered loops of the full path
= U_t rho^t(E1), a union of full rho-orbits of marked loops (genLoop is
equivariant), except that a weight-1 seam can leave the start loop alone in
its orbit (v = orbit-sum + 1 also possible; handled).  Orbit sizes at n=6:
k=2: all 2; k=3: all 3; k=4: all 4; so v is (essentially) a multiple.
Combined with l >= 1 (8.10.1):

| class | L=868 | L=869 | L=870 | L=871 |
|---|---|---|---|---|
| (4,1,1), (4,2) k=4 | UNSAT by counting | search (w=1 seam revives l=1) | UNSAT by counting | l=4, e=0 forced: search |
| (3,1,1,1), (3,3) k=3 | l=3 forced | w=1 seam case | l=3 forced | l=3 forced, e<=1 |
| involutions k=2 | l=2 or 4 | ... | ... | l in {2,4} (odd seams) |

(`runs/rho_n6_868_871.txt` accumulates the verdicts; c4 died by pure counting
at 868 and 870 in milliseconds.)

**n=5 ground truth, corrected.**  A display truncation in an earlier scan had
hidden real quasi-periods.  Full census of the eight minimal 153s:
* palindromic: #1 (pi = id: the classical construction), #0 (pi=(45)),
  #4, #6 (pi=(12)) — 4 of 8;
* k=2 quasi-periodic at the true block offset T = 76: #1 (rho type (2)) and
  #0 (rho type (2,2)) — the same two strings that carry palindromes;
* #2, #3, #5, #7: no symmetry.
`bulk_anatomy.py`'s n=6 scan (T in {434,435,436}) was correct as run.

**Search validations (all exact, uncapped):**
* `palin_arcs 4 33 id`: finds exactly the minimal 33 (27 nodes; it is a plain
  palindrome).  `rho_arcs 4 33 t`: finds the same string — the 33 is ALSO
  2-quasi-periodic.  `rho_arcs 4 33 c3`: UNSAT.
* `palin_arcs 5 153 id`: exactly 1 closure = census #1 (6,561 nodes).
  `palin_arcs 5 153 t`: exactly 3 closures = census #0, #4, #6 (2.4M nodes).
  `palin_arcs 5 153 tt`: UNSAT by the fixed-point theorem.
* `rho_arcs 5 153 t`: exactly 1 closure = census #1.  `rho_arcs 5 153 tt`:
  exactly 1 closure = census #0.  `rho_arcs 5 153 c3`: UNSAT (62,210 nodes).
  `rho_arcs 5 153 c4`: UNSAT by the seam-defect theorem.
The symmetric searches rediscover ALL six symmetric census strings and
nothing else, and correctly refuse the impossible classes.  At n=5 palindromic
lengths are odd, so no palindromic 152 exists by parity; L=151 is below HPV.

**n=6 status at this writing:** `palin_arcs 6 871 id 0 1 0 x 1` (l-floor 1)
and the rho campaign are running; see runs/.  A completed UNSAT for a class is
a publishable "no 871 with symmetry G"; any closure is an new record witness.

### 8.10.3 Sign obstructions do not exist (OQ-style negative) [V]

Edges as Cayley generators have signs: w=1: odd; w=2: tau2 odd, skip even;
w=3: 3 odd + 3 even; w=4: 12+12.  Mixed signs at every weight >= 2 mean no
mod-2 sign invariant can separate 871 from 872 — even in the weight-<=2 world
of OQ-9.  Together with the saturation theorem (8.9), the cheap-obstruction
space is empty: the remaining content of e + l = 4 is genuinely search-shaped.

### 8.10.4 LNS window repair (spec + n=5 validation) [V]

`src/window_repair.py`: tear path[i+1:j] out of a witness, re-solve the
interior EXACTLY (anchored both ends, over the torn vertex set) at budget
C_old - 1 (improvement) or C_old (plateau move).  This is the coupling of the
exact solver to the upper-bound side: a neighbourhood no k-opt move explores.
n=5 validation: drop=1 over all windows of all eight 153s must find nothing
(a(5) = 153), drop=0 must navigate the plateau; see runs/lns_plateau5.txt.
n=6 plan and cost model: see OPS.md session notes.

---

## 8.13 The phase-cell reset theorem, and the transfer convention  [V on all witnesses]

Source: GPT-5.6-Pro, 2026-07-25, third consultation. The theorem is Pro's; everything
below marked [V] is our independent verification (`src/components.py`).

### 8.13.1 The statement

For a break state `z` define the **phase cell**

```
Omega(z) = { Lambda(z), Lambda(Qz), ..., Lambda(Q^{n-3} z) },    Lambda(z) = genLoop(shift z)
```

`Q` has order `n-2`, so a cell holds at most `n-2` incidence components. An exact
weight-3 crossing connector preserves the cell (it advances `z` to `Qz`), and a component
traversed in one zero-cost block preserves it. A cell can therefore change only via an
overlength connector, an internal jump of weight `>= 3`, or a fragmented/revisited
component — charged to `eta_conn`, `eta_int`, `eta_rev` respectively. Hence

```
#{phase cells encountered}  <=  1 + eta            and        kappa <= (n-2)(1 + eta).
```

### 8.13.2 Verification, and why it is not overshooting  [V]

`python src/components.py`:

| witness | `n` | `l` | `kappa` | `beta` | `eta` | `(n-2)(1+eta)` | cells | |
|---|---|---|---|---|---|---|---|---|
| minimal 33 | 4 | 0 | 2 | 0 | 0 | 2 | 1 | **tight** |
| minimal 153, `(1,0)` | 5 | 0 | 6 | 0 | 1 | 6 | — | **tight** |
| minimal 153, `(0,1)` | 5 | 1 | 3 | 0 | 0 | 3 | 1 | **tight** |
| Houston 872 | 6 | 5 | 4 | 0 | 0 | 4 | 1 | **tight** |
| our 873 | 6 | 0 | 24 | 0 | 6 | 28 | 6 | slack 4 |

**Four of five witnesses sit exactly on the bound.** The `l = 0` consequence is
`kappa = (n-2)!`, hence `eta >= (n-3)! - 1`, giving `length >= 33` at `n = 4` and
`>= 153` at `n = 5` — **both attained**, so the theorem reproduces `a(4)` and `a(5)`
rather than overshooting them. That is the R7 calibration, passed at two values of `n`.

At `n = 6` it gives `eta >= 5` for every `l = 0` candidate, hence **`length >= 872` for
the whole `l = 0` column and every `e`** — strictly stronger than our own exhaustion,
which only reached `e <= 4` (789,180,586 nodes). Our exhaustion is now a special case of
a one-line argument, and the two agree.

### 8.13.3 The transfer convention, pinned empirically  [V] — ***`q >= 1` CORRECTED in §8.19.1***

> **The convention below is right for `q = 0` and wrong for `q >= 1`.** It was pinned
> against witnesses whose every component has `Delta_H = 0`, where the virtual break state
> and the physical block exit coincide. They do not coincide when a block is truncated by a
> gap: the correct dictionary is `z = S^q(exit)`, equivalently **physical exit `= T_q(z)`**.
> No computed result changes — `port_macros.py` matches ports on `u = T_q(z)`, which *is*
> the physical exit, so Tests A and B and the whole `M(B)` table are unaffected. What was
> wrong was this documentation. See §8.19.1.

Pro writes `z_{i+1} = Q(T_i z_i)` without fixing what `z_i` is. We determined it by
testing every one- and two-letter composition of `{shift, shift^{-1}, tau2, Q, A, P}`
against the witnesses that are known pure `Q`-runs. Exactly one convention holds, and it
holds at `n = 4, 5, 6` simultaneously:

```
the break state of a block is its EXIT vertex z
within a block :   entry = tau2(exit)              [V]  24/24, 4/4, 3/3, 2/2 blocks
between blocks :   exit_{i+1} = Q(exit_i)          [V]  all transitions, T = I
```

`entry = tau2(exit)` is the "single canonical circuit per component" / planar-hypermap
condition, and it holds on **every block of every witness we hold**. With the convention
fixed, `T_i z_i = Q^{-1}(z_{i+1})`, so the transfer is measurable per transition.

**This is direct evidence on gap (G1).** Our own `Q^4` sketch was verified only for
*single-loop star* components. Houston's 872 has component profile
`(Delta_H, beta_H, b_H, #loops)` = `(0,0,1,25)`, `(0,0,1,2)`, `(0,0,1,1)x2` — and
`T = I` holds across all three transitions, **including out of the 25-loop component.**
So the relation (G1) needed and we could not prove is confirmed on the one multi-loop
full component we possess. Still one witness, still not a proof — but it is the exact
case in question, and it holds.

### 8.13.4 The 873's `eta = 6`, split  [V]

Pro called this "the single most useful witness calculation," asking whether 6 is the
predicted minimum of five resets plus one unavoidable closure cost. It is, exactly:

```
eta_conn = 6      eta_int = 0      eta_rev = 0
defect-carrying edges: 119, 239, 359, 479, 599   -- perfectly periodic, every 120 edges
        four of weight 4 (defect 1 each) and one of weight 5 (defect 2)
FRESH RESETS (transitions where no power of P fits) = 5
distinct phase cells = 6 = 1 + 5
transfers: 18 of 23 transitions have T = I = P^{Delta_H}; the other 5 are the resets
```

So `eta = 6 = 5` forced resets `+ 1`, and the surplus unit is *identifiable*: the
weight-5 edge at position 359 carries defect 2 but buys only **one** fresh reset. One
defect unit is spent without purchasing a cell change — precisely Pro's predicted closure
cost.

**A sharp consequence worth chasing.** `kappa = 24` needs `>= 6` cells, hence `>= 5`
resets, hence `eta >= 5`; `length = 867 + eta + beta + l`. So the frame predicts the best
possible `l = 0` superpermutation is **872 with `eta = 5` and exactly six phase cells of
four components each**, and our 873 misses it by exactly the one wasted defect unit above.
Note Houston's 872 sits at the *opposite* extreme (`l = 5`, `eta = 0`, `kappa = 4`), so
the frame has at least two distinct extremal families at 872.

### 8.13.5 What is still conditional  [?]  — ***SUPERSEDED, see §8.14.4***

> **Do not build on this subsection.** The triage below was conditional on the
> two-hole phase-switch lemma. Pro subsequently *proved* the one-hole transfer and
> replaced this bound with a weaker, better-founded one: `Delta >= 4`, not
> `Delta >= 8`, and `(3,1)` is **alive** at `Delta in {4,5}`. Kept only as the record
> of what was believed on 2026-07-25 mid-day. Current frontier: §8.14.5.

The `(PC)` bound `kappa <= 4 + 3*floor(Delta/2) + 4e - beta` rests on Pro's **two-hole
phase-switch lemma** (`Delta_H = 1, beta_H = 0, eta_H = 0 => T_H = P`, and such a
component cannot be an internal through-component), which Pro states as "very strong,
proof still to be written." Substituting `kappa = 24 - 4l + Delta + beta` and `e + l = 4`,
every 871 profile collapses to the **same** condition, which we re-derived independently:

```
4 + Delta + 2*beta  <=  3*floor(Delta/2)        i.e.  Delta >= 8,  Delta != 9
```

With `Delta <= 5l` this forces **`l >= 2` for any 871**, killing `(4,0)` and all of
`(3,1)`, and leaving `(2,2)` with `Delta in {8,10}`, `(1,3)` with `Delta in {8,10..15}`,
`(0,4)` with `Delta in {8,10..20}`. Our arithmetic reproduces Pro's five-profile table
entry for entry, including its removable `(14,1,0,1,27)`. **Every remaining 871 is
therefore forced to be substantially unsaturated** — which is notable, since every
near-optimal witness anyone holds is saturated.

---

## 8.14 The interval-gap macro tables — Pro's Tests A and B, REPRODUCED  [V]

Source: GPT-5.6-Pro, 2026-07-25, fourth consultation. Verified by
`src/port_macros.py`, which shares no code with `port_theorem.py` or the
(defective) `port_enum*.c`. The algebra is self-checked first: `Q^4 = id`,
`S^5 = id`, `P = S^{-1}`, `I(Qz) = O(z)` for all 720 states, and
`rotClass(z) in Inc(Lambda(z))`.

Conventions, now fixed and cross-consistent with §8.13.3:

```
S(z) = z1 z3 z4 z5 z6 z2      P(z) = S^{-1}(z) = z1 z6 z2 z3 z4 z5
Q(z) = z1 z2 z4 z5 z6 z3      Lambda(z) = genLoop(shift z)
T_q(z) = S^{-q}(z) = P^q(z)   M_q(z) = { rotClass(S^{-j} z) : 0 <= j < q }
A_q(z) = Inc(Lambda(z)) \ M_q(z)
O(z) = (z4,z5,z6)             I(z) = (z3,z4,z5)
connector: I(z') = O(T_q(z)) and supports pairwise disjoint
```

### 8.14.1 Test A — Lemma 3  [V]

Reachable normalized prefixes of chains of **distinct ordinary** macros
(`q in {0,1}`), starting from `z = 123456`:

| length | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| prefixes | 2 | 6 | 4 | 4 | **0** |

Exactly Pro's table. So **every exact chain of distinct ordinary components has
length <= 4** — the four-full wall, now covering one-hole (`D`) macros too, not
only full ones. This is what both packet bounds of §8.14.3 rest on.

### 8.14.2 Test B — the exposed-gap budget table  [V], and extended

| `B` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| `M(B)` | 4 | 4 | 7 | 7 | **10** | **10** | 11 | 13 | 14 | 15 |
| `4 + 3*floor(B/2)` | 4 | 4 | 7 | 7 | 10 | 10 | 13 | 13 | 16 | 16 |
| reachable prefixes | 4 | 11 | 43 | 149 | **536** | 1850 | 6300 | 19979 | 64021 | 199245 |

`B = 0..5` matches Pro entry for entry, and the prefix count at `B = 4` is
**536**, Pro's figure exactly. (At `B = 5` we count 1850 against Pro's 1824; Pro
flagged its own count as being "under a nonmemoized node convention," and the
load-bearing number `M(5) = 10` agrees, so this is a counting convention, not a
disagreement about the table.)

**Past `B = 5` the arithmetic pattern breaks.** `M(6) = 11`, not 13; `M(8) = 14`,
not 16; `M(9) = 15`, not 16. So the true table is *stronger* than the
`4 + 3*floor(B/2)` extrapolation both we and Pro were implicitly using.

### 8.14.3 Consequence: the `(0,4)` column is dead for `Delta <= 9`  [V]

For `e = 0` there are no paid resets (`eta = 0`), so the entire route is **one**
exact chain of `kappa = 8 + Delta` components with exposed-gap budget `Delta`.
The stratum survives only if `M(Delta) >= 8 + Delta`:

| `Delta` | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| need `8+Delta` | 12 | 13 | 14 | 15 | 16 | 17 |
| have `M(Delta)` | 10 | 10 | 11 | 13 | 14 | 15 |
| | dead | dead | dead | dead | dead | dead |

Pro derived only `Delta = 4` (`kappa = 12` vs `M(4) = 10`). The extension kills
`Delta = 5,6,7,8,9` as well. `(0,4)` therefore survives only at `Delta >= 10`,
and each further value needs `M(Delta)`, which the Python enumeration reaches
around `B = 12`. **Note this also kills Pro's #2 ranked construction target,
`(0,4,5,0,0)`.**

### 8.14.4 Supersession notice — the triage of §8.13.5 is OBSOLETE  [V]

§8.13.5 recorded the *previous* round's conditional triage: `Delta >= 8`,
`Delta != 9`, and "`(3,1)` dies completely." That rested on the then-unproven
two-hole phase-switch lemma. In this round Pro **proved** the one-hole transfer
(Lemma 2: a tree component with `Delta_H = 1` has transfer `T = P`, and a one-hole
component is *not* an independent packet reset) and consequently replaced the
conditional bound by a **weaker but better-founded** one:

```
Delta + 4 <= 5*floor(Delta/2)      =>  Delta >= 4      (kills Delta = 0,1,2,3)
beta  + 4 <= 2*floor(Delta/2)      =>  Delta in {4,5} forces beta = 0
```

So `(3,1)` is **alive again**, at `Delta in {4,5}` with `beta = 0` and
`kappa in {24,25}`. Treat the §8.13.5 table as superseded; the current frontier is
§8.14.5. Recorded plainly because the campaign has twice been misled by carrying
a conditional result forward as if settled.

### 8.14.5 The current frontier

Unconditional or reduced-to-verified-finite-table:

- `(4,0)` dead (Theorem 1, `eta >= 5`; also our 789M-node exhaustion).
- every **saturated** `delta = 4` profile dead (`Delta >= 4`).
- `Delta <= 3` dead in every profile.
- `Delta in {4,5}` forces `beta = 0`.
- `(0,4)` dead for `Delta <= 9`  [ours, §8.14.3].

Pro's ranked live targets, with `(0,4,5)` now removed by §8.14.3:

1. `(e,l,Delta,beta,eta) = (1,3,4,0,1)` — `v=27, s=11, R=131, kappa=16`: two
   deficiency-2 cores, fourteen full components, and **one** unit of routing
   excess which cannot be a weight-4 connector (Pro §7) — it must be a component
   revisit or an internal weight-3 splice.
2. `(2,2,4,0,2)`.
3. higher-`Delta` cases.

Pro's posterior that `a(6) = 872` is now ~90%.

---

## 8.15 What the verified `M(B)` table already implies — the profile table  [V table, [?] decomposition]

`src/profile_table.py`. This extracts from the **verified** `M(B)` values everything the
packet decomposition allows, by computing the maximum **by partition** instead of by the
linear guess.

### 8.15.1 Why the partition matters

Pro applied its packet decomposition at `Delta = 4` using `max sum_i M(B_i) = 4r + 6`. But
the verified table is neither linear nor superadditive:

```
M(2) + M(2) = 14   while   M(4) = 10
```

**Spreading gap budget across chains beats concentrating it.** So `4r + 6` is not the
maximum and the true maximum must be computed. With `r = eta + 1` chains, `sum B_i <= Delta`:

```
kappa  <=  max { sum_i M(B_i) : sum_i B_i <= Delta,  r parts }
```

### 8.15.2 The table

Using `kappa = 24 - 4l + Delta + beta`, `e + l = 4`, `eta = e - beta`, `Delta <= 5l`
(split tax), and `beta > 0 => s >= beta + 1` (a bipartite cycle needs two loop vertices,
`s = 5l - Delta`):

| profile | verdict |
|---|---|
| `(4,0)` | **DEAD** — also Pro's Theorem 1, also our 789M-node exhaustion |
| `(3,1)` | **DEAD, every `Delta` and every `beta`.** Partition maximum 22 against `kappa = 24, 25` |
| `(2,2)` | alive only at `Delta = 8` (`kappa = 24`, cap 24, **equality**) and `Delta = 10` (`kappa = 26`, cap 27), both `beta = 0` |
| `(1,3)` | alive only at `Delta in {8, 11, 12, 13, 14, 15}`, all `beta = 0`, `Delta = 8, 11, 12, 13, 14, 15` all at or near **equality** |
| `(0,4)` | **DEAD for `Delta <= 13`**; `Delta = 14..20` undetermined, needing `M(B)` past the verified table |

Three consequences worth stating separately.

**`(3,1)` is dead from a verified table.** Round 2 concluded this from the *unproven*
two-hole phase-switch lemma; round 3 retracted it. The partition maximum recovers it
without that lemma. Round 2's instinct was right and round 3's arithmetic was conservative.

**Both of Pro's ranked construction targets are dead.** `(1,3,Delta=4)` — its #1 — has
`r = 2` and maximum `M(2)+M(2) = M(4)+M(0) = 14` against `kappa = 16`. `(0,4,5)` — its #2 —
died in §8.14.3. `(2,2,4)` — its #3 — has `r = 3`, maximum 18, against `kappa = 20`. The
leading candidates are now `(1,3,Delta=8)` and `(2,2,Delta=8)`, not the `Delta = 4` normal
forms.

**Every survivor sits at or one unit from equality.** That is a very rigid target and the
right place to point a targeted enumeration.

### 8.15.3 `M(B) <= B + 6` is FALSE  [V]

Extending the table: `M(12) = 19`, so `M(12) - 12 = 7`.

```
B        :  0  1  2  3  4  5  6  7  8  9 10 11  12  13
M(B)     :  4  4  7  7 10 10 11 13 14 15 16 17  19  19
M(B) - B :  4  3  5  4  6  5  5  6  6  6  6  6   7   6
```

The gap is **not monotone**, and its maximum is 7. `(0,4)` needs a gap of **8** to survive,
so `M(B) <= B + 7` still retires the profile — but the margin is a single unit, which makes
the exact constant the whole question rather than a detail. A monotone potential yielding a
clean `B + c` will not get `c = 6`.

### 8.15.4 The one hypothesis  [?]

`kappa <= sum_i M(B_i)` needs the cut pieces to be chains of **distinct** macros. A
component revisit is a repeated component, so `eta_rev > 0` is exactly where this can fail.
Everything in §8.15.2 is conditional on it. Pro is auditing it. **Do not promote §8.15.2 to
[V] until that is settled** — and note that this is the third time in this campaign a
triage table has moved, so the discipline is to keep the conditionality attached to the
number rather than in a footnote.

### 8.15.5 The same machinery applied to `delta = 1, 2, 3`  [V table, [?] decomposition]

The profile bound was built for `delta = 4`, but nothing in it is specific to that value.
Running `analyse(delta)` for `delta = 1, 2, 3`:

| `delta` | length | verdict |
|---|---|---|
| 1 | 868 | **every profile DEAD** |
| 2 | 869 | **every profile DEAD** |
| 3 | 870 | every profile DEAD **except** `(0,3)` at `Delta = 14, 15` (needs `M(14), M(15)`) |
| 4 | 871 | 8 alive, 7 undetermined (§8.15.2) |

Two things follow.

**A genuine `n = 6` calibration, not just an `n = 5` one.** The machinery independently
reports `delta = 1` empty — and `delta = 1` is the one stratum we have *verified* empty two
other ways (permutation-level DFS at 20,012 / 9,310 nodes for `(1,0)`, and a clean-room
contracted exhaustive at 764,192,583 nodes for `(0,1)`). So the bound reproduces our hardest
computational result from a fourteen-entry integer table. That is real corroboration of the
decomposition, at the one place where we have ground truth at `n = 6`.

**The `delta = 2` brute force changes role.** Our three machines are grinding `(1,1)` and
`(0,2)` at permutation level, a multi-day job. The bound says both are empty. So the search
is no longer the critical path to 870 — **it is now the sharpest available test of the
decomposition hypothesis of §8.15.4.** If it ever returns a witness, the packet decomposition
is wrong and §8.15.2 collapses. Keep it running for exactly that reason, and do not
reallocate it away.

`M(14)` and `M(15)` now decide `delta = 3` as well as `(0,4)`, which raises the value of the
C port (task #16) from "finish one profile" to "finish two".

---

## 8.16 Calibration of the macro/packet machinery — PASSES at n=4, n=5, n=6  [V]

Independent generalisation to arbitrary `n` (`src/port_macros_n.py`, written without
modifying `port_macros.py`), then run against every witness we hold. The `n = 6` table
reproduces digit for digit, including **every** prefix count (4, 11, 43, 149, 536, 1850,
6300, 19979, 64021, 199245, and newly recorded 610191, 1826904, 5389260, 15560230).

### 8.16.1 `M_5(B)`, and the profile table at `n = 5`

| `B` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M_5(B)` | **3** | 3 | 5 | 5 | 6 | 6 | 7 | 7 | 8 | 8 | 8 | 8 | 9 |
| prefixes | 3 | 8 | 30 | 96 | 289 | 759 | 2034 | 4800 | 11176 | 24442 | 51509 | 104528 | 207908 |

Feeding this through the same packet bound (`kappa = 6 - 3l + Delta + beta` at `n = 5`):

| `delta` | length | verdict |
|---|---|---|
| 0 | 152 | **every profile DEAD** |
| 1 | **153** | **ALIVE**: `(1,0) Delta=0 kappa=6 cap=6`, `(0,1) Delta=0 kappa=3 cap=3` — both **exact equality** |

**The machinery derives `a(5) = 153` exactly**, and the two live profiles at 153 are
precisely the two the eight real minimal witnesses occupy. Together with `a(4) = 33`
(§8.13.2) and `delta = 1` empty at `n = 6` (§8.15.5, where we have independent ground
truth), that is three calibrations at three values of `n`, all passed, none overshooting.

### 8.16.2 Per-witness verification  [V]

All 9 small witnesses pass, at exact equality:

- six `n=5` `(0,1)`: blocks = 3 = `kappa`, gaps `(0,0,0)`, exit sequence literally
  `z, Qz, Q^2 z`, one packet of length 3 `<= M_5(0) = 3`, no support collisions.
  Component shapes: one single-loop macro (4 classes) + two 3-loop macros (10 each) = 24.
- two `n=5` `(1,0)`: `2 * M_5(0) = 6 >= kappa = 6`. Each has exactly **one** port-failing
  transition `= eta = 1`, and it sits at the unique defect-carrying weight-4 crossing edge
  (edge 59), splitting six single-loop macros into packets 3+3. **The model's packet split
  coincides with the independent per-edge defect accounting** — two unrelated computations
  agreeing on where the anomaly is.
- `n=4` minimal 33: `M_4(0) = 2 = kappa`.

### 8.16.3 Three caveats, all material  [V]

**(i) A loader bug of ours, of exactly the shape that burned us today.** `components.py`
built witness display names from the census tag, and both `(1,0)` witnesses share
`e=1 v=6 s=0` while all six `(0,1)` share `e=0 v=7 s=4`. Any caller deduping by name kept
**one witness per stratum and silently dropped six.** So the §8.13.2 verdicts were computed
on 3 witnesses, not 9. No verdict changes — the other six behave identically, now checked —
but the loader is fixed to index witnesses, and the lesson repeats: *an aggregate that looks
right can be computed over a truncated set.*

**(ii) `A_q(z)` is not the component's real support once `l >= 1`.** For multi-loop
components `A_q` is a strict subset (a 3-loop component covers 10 classes; `A_0` is 4 of
them). `A_q ⊆ real` held on every macro of every witness, so the disjointness test is a
sound **relaxation** — fine for an upper bound on chain length. But since every stratum
passes at **exact equality**, any future attempt to *strengthen* disjointness to real
supports would kill a real witness. **The bound has no slack anywhere; do not tighten it.**

**(iii) The `q >= 1` sector is calibrated by algebra only — this is the live risk.** Every
component of every witness we possess (`n=4`, both `n=5` strata, Houston 872, our 873) has
`Delta_H = 0`. So no real object anywhere exercises the gapped-macro transfer `T_q = P^q`
for `q >= 1`, nor the interval-gap structure `M_q`. The calibration validates the packet
decomposition, the port convention, the reset accounting, and `M(0)`. It does **not**
validate the claim the whole `Delta > 0` analysis rests on.

Note also that the linear extrapolation fails *earlier* at `n = 5`: the analogue
`3 + 2*floor(B/2)` predicts `M_5(4) = 7` where the truth is 6. The table being stronger than
the linear guess is now confirmed at two values of `n`.

### 8.16.4 What this makes the `delta = 2` brute force

Caveat (iii) names the gap, and the `delta = 2` kill *runs through it*: `(0,2)` needs
`M(Delta)` for `Delta` up to 10, i.e. deep in the `q >= 1` sector. So the permutation-level
`delta = 2` search now running on three machines is **the only test we have pointed directly
at the unvalidated part of the argument.** A witness there refutes the gapped-macro model.
Keep it running.

---

## 8.17 The `M(B)` table completed, and `delta = 3` closed  [V table, [?] decomposition]

`src/macro_chain.c` -> `bin_macro_chain`, a C port of the chain enumeration, ~1500x the
Python (B=13 in 0.37 s against 561 s, 42M prefixes/s).

**Calibration first, and it is complete:** `--nopruning` reproduces all 14 `M` values *and*
all 14 prefix counts exactly (4, 11, 43, 149, 536, 1850, 6300, 19979, 64021, 199245, 610191,
1826904, 5389260, 15560230), and `--qmax 1` reproduces Test A's histogram `{1:2, 2:6, 3:4,
4:4}`. Pruned mode agrees with full enumeration at every budget `0..19` — twenty independent
agreements.

### 8.17.1 The completed table

| `B` | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|
| `M(B)` | **22** | 22 | 22 | 24 | 24 | 25 | 25 |
| `M(B) - B` | **8** | 7 | 6 | 7 | 6 | 6 | 5 |
| need `8+B` for `(0,4)` | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| | **SURVIVES** | dead | dead | dead | dead | dead | dead |

`B = 14..19` are confirmed by **full unpruned enumeration**, so they rest on no bound.

So `M(B) <= B + 6` and `M(B) <= B + 7` are **both false**: the gap reaches exactly **8**, at
`B = 14` and nowhere else. The whole `(0,4)` column hung on a single unit and it landed on
the surviving side — which is why it was right to compute it rather than accept a linear
bound.

**`Delta >= 21` needs no search.** Supports are pairwise-disjoint subsets of the 120 classes
with `|A_q| = 5 - q` exactly, so a chain of length `L` with budget `B` obeys `5L - B <= 120`,
i.e. `M(B) <= 24 + B/5`. `(0,4)` survival needs `8 + Delta <= 24 + Delta/5`, hence
`Delta <= 20`. **The `(0,4)` column is therefore decided for every `Delta`: dead except
`Delta = 14`.**

### 8.17.2 `(0,4, Delta=14)` is pinned to essentially one object

`M(14) = 22` is attained by only **2** of 44M prefixes (against 10, 47, 8, 52 at
`B = 15..18`). Both spend the entire budget and exactly 96 of the 120 classes, and they
differ only by a `z1 <-> z2` swap in macros 11-12 — which fixes both ports. So up to that
local 2-fold degeneracy the stratum is **one explicit 22-macro chain**, `q`-word
`0002 002 003 003 002 002 000`:

```
123456/0 124563/0 125634/0 126345/2 142635/0 146352/0 143526/2 124356/0
123564/0 125643/3 [163254|613254]/0 [162543|612543]/0 165432/3 142653/0
146532/0 145326/2 124536/0 125364/0 123645/2 142365/0 143652/0 146523/0
```

Both were re-validated from scratch by `port_macros.py`'s own primitives — start state, every
port equation, all `C(22,2) = 231` disjointness pairs, the budget — so `M(14) >= 22` is
**witness-certified independently of the C**. Killing `(0,4,14)` now reduces to asking whether
one explicit chain lifts to a real route.

### 8.17.3 `delta = 3` is closed, so the frame gives `a(6) >= 871`  [?] — ***RETRACTED, see §8.20***

> **This subsection is WRONG and must not be used.** It applies
> `kappa <= F_{eta+1}(Delta)`, which GPT-Pro's revisit audit shows is valid **only when
> `eta_int = eta_rev = 0`**. A component occurring in `b` chronological blocks contributes
> `d + 5(b-1)` of *exposed* budget rather than `d`, so `sum B_i <= Delta` fails — a *full*
> component split into two blocks already contributes 5. Under the safe replacement bound,
> `delta = 3` is **not** closed: `(2,1)` survives at `Delta = 0..5` and `(1,2)` at
> `Delta in {6,8,9,10}`. **`a(6) >= 871` is retracted.** `delta = 1` and `delta = 2` do
> survive the audit. See §8.20.

`(0,3)` was the last undetermined `delta = 3` case, needing `M(Delta) >= 12 + Delta` for
`Delta <= 15`. With `M(14) = M(15) = 22` against 26 and 27, both die. Re-running every
stratum with the completed table:

| `delta` | length | verdict |
|---|---|---|
| 1 | 868 | **all dead** (independently verified: two engines and a clean-room exhaustive) |
| 2 | 869 | **all dead** |
| 3 | 870 | **all dead** |
| 4 | 871 | **nine cases left** |

The nine survivors, all with `beta = 0`, eight of them at **exact equality**:

| `(e,l)` | `Delta` | `kappa` | cap | |
|---|---|---|---|---|
| `(2,2)` | 8 | 24 | 24 | equality |
| `(2,2)` | 10 | 26 | 27 | one unit of slack — the only case with any |
| `(1,3)` | 8, 11, 12, 13, 14, 15 | 20, 23, 24, 25, 26, 27 | = | equality throughout |
| `(0,4)` | 14 | 22 | 22 | equality, and pinned to one chain (§8.17.2) |

**This is conditional and must stay labelled so.** It rests on (a) the packet decomposition
`kappa <= sum_i M(B_i)` over `r = eta + 1` chains of *distinct* macros — under audit, and
`eta_rev > 0` is where it could fail — and (b) the interval-gap macro model for `q >= 1`,
which §8.16.3(iii) records as validated by algebra only, no real object having `Delta_H >= 1`.
**Do not state `a(6) >= 871` without both caveats.** The `delta = 2` search still running on
three machines is the only test pointed at (b).

---

## 8.18 `(0,4)` is dead outright — the extra-loop test  [V], same conditionality as §8.17

`(0,4, Delta=14)` was the last survivor of the `(0,4)` column (§8.17.1) and was pinned to a
single explicit 22-macro chain (§8.17.2). It is impossible.

### 8.18.1 Two structural identities

For a **tree** component `H` with `L_H` loops, `C_H` classes and `E_H` arcs, `E_H = L_H + C_H - 1`
and `Delta_H = (n-1)L_H - E_H`, so

```
C_H     = (n-2)L_H + 1 - Delta_H
hidden_H = C_H - |A_q| = (n-2)L_H + 1 - Delta_H - ((n-1) - Delta_H) = (n-2)(L_H - 1)
```

where `A_q` is the component's exposed macro support, `|A_q| = (n-1) - q`. Summing,
`R = v + (n-1)! - kappa` and `Delta = (n-2)v - (n-1)! + kappa`; both check on Houston
(`v=29, kappa=4 -> Delta=0`) and our 873 (`v=24, kappa=24 -> Delta=0`).

**Exposed gap equals actual deficiency here.** `q_H <= Delta_H` pointwise and
`sum q_H = 14 = sum Delta_H`, so `q_H = Delta_H` for every component. Hence the whole
deficiency sits on each component's boundary loop and **every non-boundary loop is full**.

### 8.18.2 The test

At `(0,4, Delta=14)`: `v = 28`, `kappa = 22`, `R = 126`, so there are `v - kappa = 6`
non-boundary ("extra") loops and `hidden = 4*6 = 24` classes beyond the macro supports. The
pinned chain's 22 supports are pairwise disjoint and cover exactly **96** classes, so the
hidden 24 are exactly the complement — determined, not chosen.

**Correction (2026-07-26): there are TWO capacity chains, not one, and their supports differ.**
Enumerating every length-22 budget-14 chain gives exactly two, sharing the `q`-word
`0002002003003002002000` and related by the `z1 <-> z2` swap, but their 96-class supports have
**symmetric difference 8**. The census printed below is chain 1's. Chain 2's is

```
(0,5): 62    (1,4): 38    (2,3): 34    (3,2): 6    (4,1): 0    (5,0): 4
```

Both have `(4,1) = 0`, so the kill below covers both and the conclusion is unaffected — but the
section as originally written reads as though there were a single support set, which a referee would
catch. Verified independently here.

Root a component's tree at its boundary loop `Lambda(z)`, whose degree is `5 - Delta_H`, so it
touches only classes of `A_q(z)`. Any other loop of the component is reached from the root
through the tree; take the first loop `l` on such a path. Its parent class lies in `A_q(z)`,
and **no other class of `l` can lie in `A_q(z)`** — that would close a cycle, and `beta = 0`.
Nor can any lie in another component's support, since components partition the class vertices.
So `l` is a full loop with **exactly 1 class in the 96 and exactly 4 in the complement**.

Over all 144 marked loops, the distribution of (classes in the complement, classes in the
support) is

```
(0,5): 58    (1,4): 42    (2,3): 34    (3,2): 8    (4,1): 0    (5,0): 2
```

**No loop has profile `(4,1)`.** So no component can hold a second loop, forcing
`v = kappa = 22 != 28`. Contradiction.

### 8.18.3 Calibrated against objects that exist  [V]

An argument that empties a stratum must be shown not to empty a stratum containing real
witnesses. Applying the identical test:

| object | `v` | `kappa` | support / complement | loops with the required profile | |
|---|---|---|---|---|---|
| Houston 872 | 29 | 4 | 20 / 100 | **24** | permits it |
| `n=5` `(0,1)` witness | 7 | 3 | 12 / 12 | **6** | permits it |
| `(0,4, Delta=14)` | 28 | 22 | 96 / 24 | **0** | forbids it |

Both real witnesses are permitted with room to spare; the hypothetical is forbidden outright.

**Consequence: the entire `(0,4)` profile is dead**, under the same two hypotheses as §8.17
(the packet decomposition, and the `q >= 1` macro model). Live `delta = 4` cases drop from
nine to **eight**.

### 8.18.4 Where the test does and does not apply

`hidden = (n-2)(L_H - 1)` is zero when every component is a single loop, i.e. when `v = kappa`,
i.e. when `s = 0`. So:

| profile | `v` | `kappa` | extra loops | extra-loop test |
|---|---|---|---|---|
| `(2,2, 8)` | 26 | 24 | 2 | **applies** |
| `(1,3, 8)` | 27 | 20 | 7 | **applies** |
| `(1,3, 11)` | 27 | 23 | 4 | **applies** |
| `(1,3, 12)` | 27 | 24 | 3 | **applies** |
| `(1,3, 13)` | 27 | 25 | 2 | **applies** |
| `(1,3, 14)` | 27 | 26 | 1 | **applies** |
| `(2,2, 10)` | 26 | 26 | 0 | vacuous — `s = 0` |
| `(1,3, 15)` | 27 | 27 | 0 | vacuous — `s = 0` |

Six of the eight are attackable this way, once their pinned chains are enumerated (they have
`r = eta + 1 > 1` chains, so `bin_macro_chain` must be run in a multi-chain mode). The two
`s = 0` cases need a different argument — and those are exactly the two for which GPT-Pro
supplied explicit cover certificates (`v = 26, Delta = 10` and `v = 27, Delta = 15`), so the
attacks are complementary rather than overlapping.

---

## 8.19 The `q >= 1` sector, validated on real objects — and a leak  [V]

§8.16.3(iii) recorded the live risk: every component of every witness anyone holds has
`Delta_H = 0`, so the gapped-macro transfer `T_q = P^q` was validated **by algebra only**.
Closed by manufacturing the missing objects (`src/delta_probe.py`): randomized greedy
generation of covering paths, **1,111 paths** yielding **36,659** clean single-loop
components with `Delta_H = q >= 1` (`q=1`: 3,213; `q=2`: 6,432; `q=3`: 9,498; `q=4`: 17,516).

Calibration first: Houston 872 and our 873 both reproduce exactly through the same pipeline
(4 and 24 components, all `Delta_H = 0`, `one_face()` empty, and the 873's five documented
fresh resets of §8.13.4 recovered).

### 8.19.1 The break-state dictionary — our convention was wrong for `q >= 1`  [V]

Measured against §8.13.3 as written (break state = physical exit), the transfer **fails**:
the fitted power is 0 for every `q`, and `omitted == M_q(exit)` held in **0 of 36,659**
components. That is not a failure of the mathematics but of our dictionary. Two identities,
verified here over all 720 states and `q = 0..4` with **0 failures in 3,600 cases each**:

```
L1   unshift(h^q(shift x)) == S^q(x)          h(x) = tau2(shift^{-1}(x))
L2   M_q(S^q x) == the classes of the q generators following the exit
```

L1 says a truncated block's *virtual* break state is `z = S^q(exit)`, equivalently

```
physical exit  =  P^q(z)  =  T_q(z).
```

At `q = 0` these coincide, which is exactly why every witness we had agreed with the wrong
statement. **No computed result moves**: `port_macros.py` matches ports on `u = T_q(z)`,
which is the physical exit, so Tests A/B, `M(B)`, the profile table and §8.18 all stand.

### 8.19.2 Under the corrected dictionary, `T_q = P^q` HOLDS  [V]

With `zhat = S^q(exit)` and exact canonical connectors (`entry' = tau2(Q(exit))`):

| `q` | 0 | 1 | 2 | 3 | 4 | closed blocks |
|---|---|---|---|---|---|---|
| transitions with `dhat = q` | 1972/1972 | **241/241** | **662/662** | **954/954** | **1563/1563** | 655/655 (`dhat=0`) |

**3,420 tested transitions, 0 counterexamples**, and 2,163 of them land on `q >= 1` targets,
so gapped-to-gapped links are directly exercised rather than only gapped-to-full.
`M_q(z)` matches the omitted classes in **31,256/31,256** terminal blocks and
`entry = tau2(z)` in all of them.

### 8.19.3 The interval hypothesis is a theorem where `e = 0`, and a LEAK where `e >= 1`  [V]

Non-contiguous omissions are **routine** in raw paths: 17.6% of `q=2` deficient loops and
19.7% of `q=3` split into two intervals. But classifying blocks and charging internal defect
gives an exact law, with no exceptions in 36,659 blocks:

| block type | omissions | internal defect paid |
|---|---|---|
| **terminal** — contiguous gap immediately after the exit (the model's macro) | `q` | **exactly 0** — 31,256 blocks |
| **closed** — circuit completed over the gap by internal jumps, transfer `= I` | `q` | **exactly `q`** — 2,745 blocks |
| **split** — non-contiguous | `q` | **1..q-1** — 2,657 blocks |

So **every defect-free deficient component is a terminal contiguous gapped macro**. Where
there is no defect budget — i.e. `e = 0` — no component can be split or closed, and the
interval-gap model is therefore **exactly right, unconditionally, in every `e = 0` stratum**.
That retires risk §8.16.3(iii) for the `(0,l)` column, including the `(0,4)` kill of §8.18.

**The leak, for `e >= 1`.** A split component hides `q` omissions for only `1..q-1` units of
defect — cheaper than the model assumes — and its transfer is not `P^q`, so it is not an
interval-gap macro at all, yet it still counts towards `kappa`. The packet bound
`kappa <= sum_i M(B_i)` therefore **undercounts capacity** by at most the number of such
components, and each costs at least one defect unit, so

```
kappa  <=  max sum_i M(B_i)  +  eta          (conservative form)
```

### 8.19.4 What survives the leak  [V]

`profile_table.analyse(delta, conservative=True)`:

| `delta` | optimistic | conservative |
|---|---|---|
| 1 | all dead | **all dead** |
| 2 | all dead | **all dead** |
| 3 | all dead | **all dead** |
| 4 | 9 alive | 20 alive |

**`delta <= 3` dies under both bounds, so `a(6) >= 871` is robust to the leak.** So is the
`(0,4)` result: §8.18 is an `e = 0` argument, and §8.19.3 makes the model unconditional
there. `(4,0)` also stays dead, independently (Theorem 1, and our 789,180,586-node
exhaustion).

What is *not* robust is the `delta = 4` narrowing for `e >= 1`. Conservatively `(3,1)`
revives at `Delta in {2,4,5}`, `(2,2)` at `{4,6,7,8,9,10}` and `(1,3)` at
`{6,8,9,...,15}`. **The eight-profile list of §8.18.4 is therefore conditional on no split
components**, and closing that is now the highest-value open question: either bound the
number of split components below `eta`, or classify their transfers so they can re-enter the
chain model as macros of their own.

---

## 8.20 The revisit audit — `delta = 3` REOPENED, `(0,4)` closed twice  [V]

GPT-Pro, fourth consultation. This retracts §8.17.3 and part of §8.15, and independently
confirms §8.18. Read this before anything above it.

### 8.20.1 Why `sum B_i <= Delta` is false  [V, reproduced]

Let a singleton marked-loop component have actual deficiency `d`, so its selected `h`-interval
has length `5 - d`. If it occurs in `b` chronological blocks of lengths `r_1..r_b` summing to
`5 - d`, each block is *separately* an interval macro with `q_j = 5 - r_j`, so

```
sum_j q_j  =  5b - (5 - d)  =  d + 5(b - 1).                      (1)
```

**Every extra occurrence of a component manufactures five units of exposed-gap budget.** A
*full* component split into two blocks has `d = 0, b = 2` and contributes `q_1 + q_2 = 5`
despite zero deficiency. So cutting at revisits and asserting `sum B_i <= Delta` is invalid,
and the same happens when an internal expensive jump splits a canonical traversal.

Pro supplies an explicit arc-level counterexample: component word `A, B, A` with `A = 1:[23456]`
full, `B = 3:[14562]` of deficiency 2, both trees, both crossings weight 3, all internal
transitions weight 2, 48 distinct vertices. Exposed pieces `q = 4, 2, 1` give packet budget 7
against actual `Delta = 2`. The two `A`-pieces have complementary supports and together
reconstruct the full component — the coupling ordinary `M` forgets.

### 8.20.2 The safe replacement bound, and what it leaves alive  [V, reproduced]

With `F_r(B) = max { sum_i M(B_i) : sum B_i <= B, r parts }`:

```
kappa  <=  eta_rev + eta_int + F_{1 + eta + eta_rev}(Delta).           (2)
```

The original `kappa <= F_{eta+1}(Delta)` is recovered **exactly in the sector
`eta_int = eta_rev = 0`**, i.e. when all routing excess is connector excess.

We reimplemented (2) independently, maximising over every split of `eta` into
`(eta_conn, eta_int, eta_rev)`, and reproduce Pro's sectors **entry for entry**:

| `delta` | verdict under (2) |
|---|---|
| 1 | **all dead** |
| 2 | **all dead** |
| 3 | **NOT closed**: `(2,1)` at `Delta = 0..5`, `(1,2)` at `Delta in {6,8,9,10}` |
| 4 | wide open for `e >= 1` |

(`(3,0)` and `(4,0)` also appear, but `l = 0` is dead unconditionally by the reset theorem.)

**Historical correction at this 2026-07-25 checkpoint:** `a(6) >= 871` was
retracted here. The honest ladder at that time was:

| claim | status |
|---|---|
| `a(6) >= 869` | **rigorous** — two engines on `(1,0)`, a clean-room exhaustive on `(0,1)` |
| `a(6) >= 870` | **conditional** on the clean-component `q`-reduction; `delta = 2` survives the audit |
| `a(6) >= 871` | **not established at this checkpoint** — the `delta = 3` revisit sectors above; later closed in §8.29.10 |

This is the third time a triage table has moved. The pattern is consistent: each move came
from someone checking a *stated hypothesis* rather than the arithmetic built on it.

### 8.20.3 `(0,4, Delta=14)` dies a second, independent way  [V, verified here]

Pro kills the two `M(14) = 22` chains by a covering certificate rather than our extra-loop
argument (§8.18). For each chain it exhibits **8 uncovered rotation classes that pairwise
lie in no common additional marked loop**, so covering them needs `>= 8` extra loop vertices
while only `28 - 22 = 6` exist. Verified here:

| | classes | pairs of the 8 sharing a marked loop |
|---|---|---|
| Variant A (macros 11-12 = `163254, 162543`) | 8 distinct, all in the 24-class complement | **1 of 28**, and that loop is already macro 13's boundary loop, hence not *additional* |
| Variant B (macros 11-12 = `613254, 612543`) | 8 distinct | **0 of 28** |

Two independent arguments — ours by loop profile, Pro's by pairwise class independence — now
give the same verdict. `(0,4)` is dead at every `Delta`, conditional only on the clean-component
`q`-reduction.

### 8.20.4 Test C is retracted, and replaced by something stronger  [L, Pro]

Pro withdraws its earlier claim that two one-hole loops joined by an improper skip expose a
`q = 1` macro, **and the figures 30,240 / 7,920 / 11 that went with it** — those were
unverified and should not be cited (they appear only in `docs/FOLLOWUP3_FOR_GPT.md`, which is
an outbound prompt, not a findings doc).

The replacement is a direct Cartesian enumeration — no exact-cover branching, no exclusion
rule, i.e. not the failure mode that bit our own cover enumerator: unordered pairs of distinct
marked loops, one omitted incidence from each, the remaining eight edges, keeping only
connected acyclic skeletons. **22,320 labelled skeletons, 0 valid one-block routes.** By
contrast a singleton loop with one gap of length `q` gives 720 skeletons and 720 routes for
each `q = 1,2,3,4`, one canonical traversal each.

So the minimal two-deficient-loop skip core **does not exist**. What remains open is a larger
reduced core where full-tree decorations make several improper skips jointly viable. The right
statement of the remaining conjecture is therefore not a transfer identity but a
**no-exotic-skip-core theorem**:

> In an `e = 0`, `beta_H = 0`, one-block component whose loop masks are cyclic `h`-intervals,
> every traversal — including all improper-skip chord configurations — admits an external
> interval-macro relaxation `A_q(z)` with `q <= Delta_H`.

Pro has also realised the multi-loop `q = 1, 2, 3` components we said nobody had: one deficient
loop plus two full decorating loops, cycle rank zero, no improper skip, external transfer
exactly `T_q = P^q`, with 14/13/12 arcs and 72/66/60 vertices, each parsing to exactly the
intended distinct permutation path.

### 8.20.5 The single remaining reduction

Both the `(0,4)` closure and the `delta = 2` closure are conditional on exactly one thing:
**classify or eliminate exotic improper-skip cores.** Everything else in the `q >= 1` sector is
now either proved or witnessed on real objects (§8.19).

---

## 8.21 The `s = 0` slice is finite and unconditional — 19 cases  [V]

Generalising the argument by which a clean-room thread eliminated `(1,3, Delta=15)`.

### 8.21.1 The block identity  [V]

For a covering simple path of length `L`, `R` arcs, `s = R - 120`, `B` maximal weight-2
blocks, `x` total boundary excess over weight 3:

```
weight-1 edges = 720 - R    inter-arc edges = R - 1    B - 1 of them are boundaries
total weight = (720 - R) + 2(R - B) + 3(B - 1) + x = 717 + R + B + x = L - 6

                        B + x = (L - 843) - s
```

Verified: Houston 872 (`R=145, s=25, B=4, x=0`, predicted 4) and our 873 (`R=120, s=0, B=24,
x=6`, predicted 30). `x` equals `eta_conn` on both. **This uses no packet decomposition, no
macro model and no `q`-reduction** — it is arithmetic on the weight of a path.

### 8.21.2 Why `s = 0` is finite  [V]

At `s = 0`, 120 arcs over 120 classes and 720 vertices forces every arc to be a *full*
six-vertex rotation run; the weight-2 successor is then forced, so a block is confined to one
marked loop and holds at most 5 arcs. Hence every entered loop occupies at least one block:

```
24 + l = v <= B <= L - 843 = 24 + delta,        Delta = 5l
```

giving exactly `e + 1` disjoint exhaustive cases per profile.

**This step is `s = 0`-only.** Houston has `s = 25`, `B = 4 < v = 29`, with blocks of 5, 10
and 125 arcs — at `s > 0` one block sweeps many loops. Bounding `B` for `s > 0` is the open
question, and it is now the *only* missing piece of a fully unconditional treatment.

### 8.21.3 The map

| `delta` | `(e,l)` | `Delta` | `v` | `B` range | cases | status |
|---|---|---|---|---|---|---|
| 2 | `(1,1)` | 5 | 25 | 25–26 | 2 | open |
| 2 | `(0,2)` | 10 | 26 | 26 | 1 | open |
| 3 | `(2,1)` | 5 | 25 | 25–27 | 3 | open |
| 3 | `(1,2)` | 10 | 26 | 26–27 | 2 | open |
| 3 | `(0,3)` | 15 | 27 | 27 | 1 | open |
| 4 | `(3,1)` | 5 | 25 | 25–28 | 4 | open |
| 4 | `(2,2)` | 10 | 26 | 26–28 | 3 | `B=26` exhausted 0; `B=27,28` partial |
| 4 | `(1,3)` | 15 | 27 | 27–28 | 2 | **both exhausted 0 — profile DEAD, unconditionally** |
| 4 | `(0,4)` | 20 | 28 | 28 | 1 | open (dead conditionally by §8.17) |

`l = 0` rows omitted: dead unconditionally by the reset theorem.

**19 cases, 3 exhausted, 16 open.** The map reproduces the actually-run case splits for both
worked profiles exactly (`B = 27, x = 1` and `B = 28, x = 0` for `(1,3,15)`; `B = 26, x = 2`
then `27, 28` for `(2,2,10)`), which is the check that this is the right generalisation.

### 8.21.4 Standing of `(1,3, Delta=15)`

Exhaustive, receipted: `B = 27` gives 0 routes; `B = 28` gives 0 over 320/320 shards,
35,033,415,361 states, 576,715,685,070 transition candidates. The `B = 28` case is exactly one
extra block occurrence — a split or revisit — i.e. the configuration §8.20.1 showed the packet
bound cannot see. It was enumerated, not modelled.

**[agent + receipts verified 2026-07-25, see 8.24.1] — still not [V].** This enumeration was run by an outside clean-room
thread. **No receipts, engine or logs for it exist in this repo or on this machine, and the
orchestrator has never re-run it.** Its reduction arithmetic is unconditional and we have
checked that independently; its 35-billion-state *verdict* has exactly the trust profile of the
port enumeration that failed on 2026-07-25 morning (§8.16.3(i), OPS C4). Demote to [V] only when
the 320-shard receipts are imported and spot-checked, or when one of our own implementations
reproduces both cases. Every other
`delta = 4` kill in this document, including §8.18, is conditional on the clean-component
`q`-reduction.

### 8.21.5 Why `delta = 3` is now the priority

`a(6) >= 870` is conditional and `a(6) >= 871` is unclaimable (§8.20.2). The reopened sectors
are `(2,1) Delta=0..5` and `(1,2) Delta in {6,8,9,10}`; their `s = 0` members `(2,1,5)`,
`(1,2,10)` and `(0,3,15)` are **6 finite cases** in the table above. They sit *outside* the
eight-profile shortlist, which was selected by the refuted bound.

---

## 8.22 THE BLOCK/COMPONENT CONFINEMENT THEOREM — the whole problem becomes 189 finite cells  [V]

GPT-Pro, fifth consultation. This answers the `s > 0` question of §8.21.2 and supersedes the
`s = 0` restriction entirely. **Every identity below is verified here on all 10 witnesses.**

### 8.22.1 The theorem

> **Every maximal weight-2 block lies entirely inside one connected component of `D(P)`.**
> Hence `B >= kappa`.

*Proof.* An arc `A` ends at `x`; let `y = shift(x)`. Maximality means `x -> y` is unused, so `y`
starts another arc. Let `C = rotclass(x) = rotclass(y)`. There are exactly two weight-2
successors of `x`:

- **improper skip** `t = shift^2(x) = shift(y)`: the target arc lies in the same class `C`, so
  both arc-edges meet the class vertex `C` — same component.
- **proper** `t = tau2(x)`: since `genLoop(tau2(x)) = genLoop(shift(x)) = genLoop(y) =: L`, the
  arc starting at `y` supplies the incidence edge `(C, L)`, and the target arc also meets `L`.
  So source arc — `C` — `(C,L)` — `L` — target arc is a path in `D`.

Both flavours stay inside one component; component id is constant along a block; every
component contains an arc, so blocks surject onto components. ∎

With `|E(D)| = 120 + s` and `|V(D)| = 120 + v`,

```
beta = |E| - |V| + kappa   =>   kappa = v - s + beta   =>   B >= v - s + beta >= v - s
```

**No interval-macro reduction, no deficiency assumption, no improper-skip classification.** The
thing that defeated four rounds of the macro programme is handled by Euler characteristic.

### 8.22.2 The exact range, and the unconditional sharding formula

`L = 6 + wt(P) = 843 + s + B + x` (§8.21.1) and `L = 867 + e + l` with `v = 24 + l` give

```
B + x = v - s + e
```

Combining with `B >= v - s + beta`:

```
v - s + beta  <=  B  <=  v - s + e
```

and, without fixing `beta`, the completely unconditional split

```
B = v - s + j,     x = e - j,     j = 0, 1, ..., e
```

so **every `(e, l, s)` cell has exactly `e + 1` values of `B`.** At `n = 6`, with `s = 5l - Delta`:
`B = 24 - 4l + Delta + j`.

The `j` has exact meaning: `j = beta + eta_rev + J_int` and `x = eta_conn + eta_int - J_int`,
where `J_int` counts weight-`>=3` block boundaries whose two arcs stay inside one `D`-component
and `eta_rev = X - kappa + 1` with `X` the number of component-crossing boundaries. So
`j + x = e` partitions the excess exactly. **A revisit does not break the bound — it raises `B`,
exactly as it should.** That is the failure mode of §8.20.1, repaired rather than worked around.

### 8.22.3 Verification  [V]

Regression assertions `kappa == v-s+beta`, `B >= kappa`, `B+x == v-s+e`, `j = B-(v-s)`,
`0 <= j <= e`, `x == e-j`, on every witness:

| witness | `v` | `s` | `kappa` | `beta` | `e` | `B` | `x` | `j` | |
|---|---|---|---|---|---|---|---|---|---|
| n=4 minimal 33 | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | all hold |
| n=5 minimal 153, `(1,0)` | 6 | 0 | 6 | 0 | 1 | 6 | 1 | 0 | all hold |
| n=5 minimal 153, `(0,1)` ×6 | 7 | 4 | 3 | 0 | 0 | **3** | 0 | 0 | all hold, all six |
| **Houston 872** | 29 | 25 | 4 | 0 | 0 | **4** | 0 | 0 | all hold, **at equality** |
| our 873 | 24 | 0 | 24 | 0 | 6 | 24 | 6 | 0 | all hold |

Houston is the severe test — it has `s = 25` and a **125-arc block spanning 25 loops**, which is
what defeated our own attempt to generalise `B >= v`. The theorem predicts `B = v - s = 4`
exactly, and its four components have `(v_H, s_H, beta_H) = (25,24,0), (2,1,0), (1,0,0),
(1,0,0)`: the local bound `v_H <= 1 + s_H - beta_H` is **tight** on the 25-loop component. Our
own `s = 0` argument (§8.21.2) is the special case: `s = 0` forces every class vertex to have
degree 1, so `D` is a union of stars, `beta = 0`, and `B >= v`.

### 8.22.4 The whole problem is now 189 unconditional cells

| `delta` | length | cells | breakdown |
|---|---|---|---|
| 2 | 869 | **26** | `(2,0)`:3, `(1,1)`:12, `(0,2)`:11 |
| 3 | 870 | **60** | `(3,0)`:4, `(2,1)`:18, `(1,2)`:22, `(0,3)`:16 |
| 4 | 871 | **115** | `(4,0)`:5, `(3,1)`:24, `(2,2)`:33, `(1,3)`:32, `(0,4)`:21 |

Our count reproduces Pro's 26 / 60 / 115 exactly. Removing the `l = 0` rows — dead
unconditionally by the reset theorem — leaves **23 + 56 + 110 = 189 cells**, and deciding all
of them decides `a(6)`, with **no conditional hypothesis anywhere**: not the packet
decomposition, not the interval-gap model, not the clean-component `q`-reduction, not the
no-exotic-skip-core theorem.

Of the 189, exactly **2 are done** — `(1,3, s=0)` at `B = 27` and `B = 28` (§8.21.4).

Also note the last row explains, unconditionally, why every `(0,4)` analysis reduced to a single
chain of `8 + Delta` components: `e = 0` forces `j = x = 0`, hence `B = 8 + Delta` exactly.

**Caveat, matching §8.19.1.** `R, s, B, D, beta` must all come from the *same* path
decomposition. For a wasteful string with repeated permutation windows these are
parse-dependent; shortcut to the simple path first, then the theorem applies canonically.

---

## 8.23 Two unconditional filters — 189 cells to 149, and delta=2 to 12  [V]

GPT-Pro, sixth consultation. Both filters verified here (`src/profile_table.py`,
`filter_F1` / `filter_F2` / `beta_max` / `surviving_cells`, with tests).

### 8.23.1 The filters

The raw reset bound `kappa <= (n-2)(1+eta)` does **not** survive deficient or cyclic
components — those separate phase packets without spending `eta`. The unconditional
generalisation counts them. With `h` = number of components that are deficient or cyclic,
`h <= Delta + beta`, and each `Q`-orbit holding `n-2` states:

```
kappa <= (n-1)h + (n-2)(eta+1)  <=  (n-1)Delta + beta + (n-2)(e+1)
```

Substituting `kappa = (n-2)! - (n-2)l + Delta + beta` and cancelling `beta`:

```
F1:   Delta + delta >= (n-3)! - 1              at n=6:   Delta + delta >= 5
```

A second filter comes from the exact-tree-chain lemma (a chain of distinct one-block tree
components with total deficiency `D` has length `<= (n-2)(D+1)`, using the verified `L3`
overlap multiset `{3,3,5,5,5,5}`), after cutting the route at cyclic components, at
multi-block components, and at weight-`>=4` boundaries:

```
F2:   (n-3)Delta + (n-2)delta + (n-1)(j-beta) >= (n-2)! - (n-2)
      at n=6:   3*Delta + 4*delta + 5*(j-beta) >= 20
```

Since `beta >= 0` only makes F2 harder, a whole cell dies when `3Delta + 4delta + 5j < 20`.

### 8.23.2 Calibration — both filters are TIGHT on everything that exists  [V]

| object | `Delta` | `delta` | F1 `Delta+delta` vs `(n-3)!-1` | F2 lhs vs rhs | |
|---|---|---|---|---|---|
| n=4 minimal 33 | 0 | 0 | 0 vs 0 | 0 vs 0 | **equality** |
| n=5 minimal 153 `(1,0)` | 0 | 1 | 1 vs 1 | 3 vs 3 | **equality** |
| n=5 minimal 153 `(0,1)` | 0 | 1 | 1 vs 1 | 3 vs 3 | **equality** |
| **Houston 872** | 0 | 5 | 5 vs 5 | **20 vs 20** | **equality** |
| our 873 | 0 | 6 | 6 vs 5 | 24 vs 20 | slack |

Houston sits exactly on **both**. F1 also states the exact point at which saturation becomes
possible: `Delta = 0` forces `delta >= 5` at `n = 6`, which is why Houston's 872 is saturated
and no saturated shorter path can be.

### 8.23.3 The elimination, reproduced exactly  [V]

| rung | cells | killed by F1+F2 | remain |
|---|---|---|---|
| `delta = 2` | 23 | **11** | **12** |
| `delta = 3` | 56 | **15** | **41** |
| `delta = 4` | 110 | **14** | **96** |
| total | 189 | **40** | **149** |

**All 12 surviving `delta = 2` cells have `beta = 0`** — every one is an incidence forest:

```
(1,1): (s,j) = (0,0) (0,1) (1,0) (1,1) (2,1)          B = 25 26 24 25 24
(0,2): (s,j) = (0..6, 0)                              B = 26 25 24 23 22 21 20
```

The branch bound `beta <= min(j, s-1, floor((3Delta+4delta+5j-20)/5))` stratifies the 149:
**105 forced `beta = 0`, 35 allow `beta <= 1`, 9 allow `beta <= 2`, none allow `beta >= 3`.**

Parity kills nothing: `f = v - s + 2beta - 2g` makes `f == l - s (mod 2)` an Euler tautology.

### 8.23.4 Corrections to our record  [V]

The general block identity is `wt(P) = n! + R + B - 3 + x`, hence `B + x = v - s + e` for all
`n`. Our `n = 5` statement `wt = 96 + R + B + x` in an outbound prompt was **wrong** — the
constant is **117**, so `wt = 141 + s + B + x` and `L = 146 + s + B + x`. (The `s = 0` form
used in the implementation spec, `141 + B + x`, was correct, so nothing built on the error.)

Symmetry: `S_6` acts **freely** on directed Hamiltonian paths, so fixing `pi_0 = 123456` is an
exact factor of **720**. Reversal gives at most another factor 2, but **not uniformly** — no
theorem excludes self-reversing paths. Endpoint pairing reduces 719 endpoint shards to 397.

---

## 8.24 Sol thread #1: seven more cells dead, and the confinement theorem proved twice  [V receipts]

`(2,2, s=0)` at `B = 26, 27, 28` and `(3,1, s=0)` at `B = 25, 26, 27, 28` are all exactly
zero — **7 further cells**, none of which F1/F2 touch (both have large `Delta`, so they
genuinely required the search).

**The thread independently proved `B >= kappa = v - s + beta`** — the same theorem GPT-Pro
derived. Two independent derivations of the load-bearing structural result.

### 8.24.1 Receipts, spot-checked here  [V]

The §8.21.4 demotion was made because no receipts existed in this repo. They exist now, and
this is what re-summing them shows — more than the audit asked for:

```
320 receipts, 320 distinct job names, ALL status=EXHAUSTIVE, all returncode 0
one binary SHA throughout (05968324fd28)
partition provably complete: 5 first-degree x 64 prefix = 320,
  every first-degree shard appears exactly 64 times, every prefix shard exactly 5 times
summed nodes      35,033,415,361   == aggregate
summed candidates 576,715,685,070  == aggregate
summed solutions  0
```

The new `send_to_sol1` deliverables carry a SHA-256 manifest that verifies **39 OK, 0 FAILED**.

**Status upgraded from [agent] to [agent + receipts verified], not to [V].** What is verified
is the *bookkeeping*: the partition is complete, no shard is missing or non-exhaustive, and the
totals re-sum. What is **not** verified is the *engine* — we have neither re-run it nor read
it. Full `[V]` waits on one of our own independent implementations reproducing the cases, which
is what the running workflow is for.

### 8.24.2 Where the 189 stand

```
189 cells  ->  149 survive F1+F2  ->  9 exhausted by Sol #1  ->  140 open
delta = 2:  12 cells open, all beta = 0     <- the immediate target for a(6) >= 870
```

---

## 8.25 Houston is unconditionally optimal among SATURATED paths — the real question is whether unsaturation can pay  [V]

A corollary of F1 (§8.23) that reframes the whole remaining problem.

### 8.25.1 The statement

F1 is `Delta + delta >= (n-3)! - 1`, unconditional. At `n = 6` that is `Delta + delta >= 5`.
Setting `Delta = 0`:

```
saturated  =>  delta >= 5  =>  length = 867 + delta >= 872
```

Houston's 872 is saturated and attains it. Therefore:

> **No saturated covering path is shorter than 872, and Houston's is optimal among them.**
> Unconditionally — F1 uses no interval macros, no `q`-reduction, no exotic-skip assumption.

Equivalently, by length:

| target | forced by F1 |
|---|---|
| 871 | `Delta >= 1` |
| 870 | `Delta >= 2` |
| 869 | `Delta >= 3` |

### 8.25.2 What is left — CORRECTED

> **An earlier version of this subsection claimed that every near-optimal covering path ever
> exhibited is saturated. That is FALSE, and the counterexamples were sitting in this repo.**
> `data/witnesses_872/` holds a 22,062-witness census of length-872 superpermutations, of which
> **512 are unsaturated**: `(0,5,Delta=2)` 470, `(0,5,Delta=3)` 19, `(0,5,Delta=4)` 4,
> `(0,5,Delta=5)` 10, `(1,4,Delta=2)` 9. Verified directly rather than from the census table —
> `data/witnesses_872/e0_l5.txt` line 192 is a genuine 872 superpermutation (independent
> covering scan 720/720, simple path) with `e=0, l=5, s=23, R=143, v=29, Delta=2, kappa=6,
> beta=0`, carrying **slack 2 on F1**. Found by a max-effort adversarial review; the error was
> mine, made by reasoning from the four witnesses in `components.load_cases()` without opening
> the census in our own `data/` directory. Same shape as the loader bug of §8.16.3(i):
> *an aggregate computed over a truncated set.*

The correct statement is narrower. Every **exact optimum at `n <= 5`**, plus Houston's 872 and
our 873, has `Delta = beta = j = 0` and sits at equality on F1 and F2. But **unsaturation
already achieves parity with Houston at 872** — it is common, not exotic. So the open question
is not "can an unsaturated near-optimal object exist" (they do, in quantity) but the strictly
harder "can unsaturation gain a length unit".

Note also that these 512 sit with slack 2–5 on F1 and `>= 6` on F2, so the length-872 achievable
set is **deep inside** the known relaxation rather than on its boundary. Any argument of the form
"every optimum is tight on every inequality, so we have a complete facet description" is
therefore unsupported — and in any case that tightness is a **derivation artefact**: F1 and F2
survived a selection loop in which every candidate inequality violated by a known witness was
discarded as unsound (`sum B_i <= Delta` and `M(B) <= B+6` both died exactly that way on
2026-07-25). Tight-on-Houston is the loop's fixed point, not evidence about the problem.

So the entire remaining question — all 130 open cells — is:

> **Can unsaturation buy anything?**

No unsaturated near-optimal object has ever been exhibited, at any `n`. Every cell still open
requires one. This is the sharpest available statement of what is left, and it explains in
retrospect why every structural attack has been tight on Houston: we keep rediscovering facets
of a system whose optimum Houston already is.

### 8.25.3 Why this is not yet a proof of `a(6) = 872`

`Delta >= 1` is a real possibility, not an absurdity. Deficiency buys components — each omitted
incidence raises `kappa` by one unless topology compensates (`kappa = 24 - 4l + Delta + beta`),
and more components mean more `Q`-phase capacity. F1 and F2 already price that trade and the
130 survivors are exactly the price points not yet excluded. What is missing is a theorem
saying the trade never nets out, or a sharpening that closes the remaining margin — the `(0,2)`
cell at `s = 6` sits at **exact equality** in the chain lemma (chain 20, cap 20).

---

## 8.26 The clean-component reduction is discharged — `a(6) >= 870`, with the conditionality MOVED not removed  [V arithmetic, [L] lemmas]

GPT-Pro, seventh consultation. This is the largest single advance of the campaign, and the
status line matters as much as the result.

### 8.26.1 What Pro proved

**Lemma 1 (first-occurrence normal form).** A shortest superpermutation has a representative
whose induced Hamiltonian path satisfies: every permutation window strictly inside a
maximal-overlap bridge has already appeared. Proof: trim, order by first occurrence at positions
`t_i`, note `wt(pi_i, pi_{i+1}) <= t_{i+1} - t_i`, sum to get `n + sum wt <= |S|`; overlap-
concatenation is another superpermutation, so minimality forces equality **termwise**. Hence an
improper edge `u -> shift^2(u)` requires `shift(u)` to be old.

**Lemma 2.** In that normal form, a same-block improper skip forces `beta_H >= 1`.
**Corollary.** A one-block tree component is skip-free.
**Lemma 3.** A one-block skip-free component has at most one deficient loop — exactly one iff
`Delta_H > 0`, and none when `Delta_H = 0` (then every loop is full) — whose selected
generators, when present, form a single cyclic `h`-interval, and its transfer is exactly
`P^q` — established from bijectivity of `sigma` on the component's selected incidences, with
no leaf-by-leaf case analysis. (Wording aligned with `lemma:pro-L3`; the earlier "exactly one"
phrasing was refuted by every full component of Houston's 872.)

> **Every clean component is an interval-gap macro `(A_q(z), P^q z)` at arbitrary local surplus.**

Positive surplus is therefore **not** an anomaly: Houston's 25-loop component and a one-loop star
have the same external interface. Only the at-most-`j` cyclic or revisited components need a
`sigma`-graded catalogue. **No `M_sigma` table is needed** — the original `M(B)` applies to every
clean packet. This discharges the clean-component `q`-reduction that everything was conditional on.

### 8.26.2 Consequence, verified here

For `e = 0`: `beta = j = x = eta = 0`, so the whole route is ONE exact chain of clean macros with
total gap `Delta`, giving `kappa <= M(Delta)`. Checking every open `e = 0` cell:

| profile | cells | verdict |
|---|---|---|
| `(0,2)` `s=1..6` | 6 | all DEAD, `kappa` exceeds `M(Delta)` by 10–15 |
| `(0,3)` `s=1..12` | 12 | all DEAD |
| `(0,4)` `s=1..18` | 18 | 17 DEAD by `kappa <= M(Delta)`; **`s=6` is an exact tie** (`kappa=22`, `M(14)=22`) and dies instead by the two eight-class non-lift certificates (§8.20.3) and by our extra-loop test (§8.18) |

So 36 `e = 0` cells die, by **two** arguments not one — worth recording, since Pro's summary
reads as though the `M`-table alone does it.

The three remaining `delta = 2` cells, excising at most `j` anomalous components and cutting at
the `x` overlength boundaries so `kappa - j <= F_{1+j+x}(Delta)`:

| cell | `kappa` | clean capacity | verdict |
|---|---|---|---|
| `(1,1) s=1 j=0` | 24 | `F_2(4) = 14` | DEAD, misses by 10 |
| `(1,1) s=1 j=1` | 24 | `14 + 1` | DEAD, misses by 9 |
| `(1,1) s=2 j=1` | 23 | `F_2(3) + 1 = 12` | DEAD, misses by 11 |

**All nine `delta = 2` cells are dead**, and by margins of 9–11 components. The earlier
near-equalities in F2 were entirely an artefact of pricing a deficient component as a free phase
reset; priced correctly the same cell misses by ten.

### 8.26.3 `a(6) >= 870` — and exactly what it rests on

`130 -> 91` cells, and the `delta = 2` rung closes. **But this is not "unconditional" in the
plain sense and must not be written that way.** What changed is *which* hypothesis it rests on:

| was conditional on | now conditional on |
|---|---|
| the clean-component `q`-reduction (broke repeatedly) | **Pro's Lemmas 1–3** — proved, but by Pro, and **not yet verified by us** |
| | our `M`-table (verified two ways, ours) |
| | the safe-excision arithmetic (verified, ours) |
| | the `delta = 1` rung — **strong but uncertified**: `(0,1)` rests on a single engine |

So `a(6) >= 870` **cannot be stronger than `a(6) >= 869`**, and the cold audit established that
869 is not certified. The honest ladder entry is: *870 follows from 869 plus Lemmas 1–3.* That
is a genuine upgrade — the broken hypothesis is gone — but the weaker word is the right one.

### 8.26.4 A counterexample that must be wired into every engine  [L, to reproduce]

Pro exhibits a `sigma = 2` block, valid in the **metric** closure, with two improper skips and
transfer **not** `P^q`: exit `245163` where `P^8(123456) = 145623`. It is excluded only by
first-occurrence normal form — its overlap string contains the skipped permutation before its
scheduled occurrence.

So `P^q` is **false for arbitrary metric paths and true only for canonical ones.** Every engine
in this campaign must be audited for which of the two it implements. Pro supplies the exact
expected disagreement, which is the ideal calibration:

| `sigma` | metric-local records | canonical records |
|---|---|---|
| 0 | 5 | 5 |
| 1 | 165 | 165 |
| 2 | **4,278** | **4,193** |
| 3 | **104,984** | **100,443** |

A metric engine and a canonical engine should disagree by exactly those amounts. Agreement where
they should differ means one of them has silently imposed or dropped canonicity.

Pro's `sigma`-catalogue (rooted cores 1 / 25 / 790 / 27,715; complete clean routes 5 / 53 / 857 /
14,642, all with external family `P^q` only; 39 same-block skips at `sigma = 3`, all in `beta_H = 1`
components) is **[L] pending clean-room reproduction**.

---

## 8.27 Triage of the 91 open cells, and the endgame is six  [V]

Extending §8.26's excision arithmetic across every open cell, with

```
kappa  <=  j  +  F_{1 + c + x}(Delta)
```

where `c` is the route-cuts allowed per anomalous component. All 91 have `s >= 1` and `e >= 1`
(the `s = 0` slice was cleared exhaustively, the `e = 0` slice by §8.26).

| pricing strength | `delta = 3` survivors | `delta = 4` survivors |
|---|---|---|
| paranoid, `c = 2j` | 6 of 23 | 50 of 68 |
| **Pro's §8.26 form, `c = j`** | **0 of 23** | 25 of 68 |
| reuse-determinacy, `c = 0` | 0 of 23 | **6 of 68** |

### 8.27.1 `delta = 3` needs only a correct lemma, not a sharp one

At Pro's own pricing every `delta = 3` cell dies, with margins 3–8:

```
(2,1): s=1 j=0,1,2 -> 6,5,4    s=2 j=0,1,2 -> 8,7,6    s=3 j=1,2 -> 6,5
(1,2): s=1 -> 5,4   s=2 -> 4,3   s=3 -> 6,5   s=4 -> 5,4
       s=5 -> 7,6   s=6 -> 6,5   s=7 -> 8,7   s=8 j=1 -> 6
```

So the outstanding anomaly-pricing lemma can be generous and still close the rung. `a(6) >= 871`
is one bookkeeping lemma away, at the same conditionality as 870.

### 8.27.2 The endgame is six exact ties

No pricing strength settles `delta = 4`. Even assuming reuse never resets the phase, six cells
survive — each an **exact tie**, each with `j = 0`, i.e. purely clean routes already covered by
Lemmas 1–3:

| cell | `Delta` | `x` | `kappa` = cap | attaining splits |
|---|---|---|---|---|
| `(2,2) s=2` | 8 | 2 | 24 | `(4,2,2)`, `(4,4,0)` |
| `(1,3) s=1` | 14 | 1 | 26 | `(7,7)`, `(10,4)`, `(12,2)`, `(14,0)` |
| `(1,3) s=2` | 13 | 1 | 25 | `(9,4)` |
| `(1,3) s=3` | 12 | 1 | 24 | `(8,4)` |
| `(1,3) s=4` | 11 | 1 | 23 | `(7,4)` |
| `(1,3) s=7` | 8 | 1 | 20 | `(4,4)` |

**These six cells are the entire remaining obstruction to `a(6) = 872`.** The attack is the one
that killed `(0,4, Delta=14)`: pin the chain, then show the pinned chain cannot lift (§8.17.2 +
the eight-class non-lift certificates of §8.20.3). The open question is whether that generalises
across weight-`>=4` boundaries.

Note the two-sidedness: a residual family instead of a certificate is a **witness blueprint**,
and would be the first principled 871 target in twelve years of failed hunts.

### 8.27.3 Pro's lemmas re-prove the weakest rung  [V, pending Pro's confirmation of L1–3]

`(0,1)` has `e = 0`, so `beta = j = x = eta = 0`: one exact chain of clean interval macros with
`kappa = 25 - s = 20 + Delta` and gap budget `Delta`. Then `kappa <= M(Delta)` gives

| `s` | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| `kappa` | 25 | 24 | 23 | 22 | 21 | 20 |
| `M(Delta)` | 10 | 10 | 7 | 7 | 4 | 4 |
| margin | 15 | 14 | 16 | 15 | 17 | 16 |

**`(0,1)` dies structurally at every `Delta`.** That stratum is the half of the `delta = 1` rung
resting on a *single* clean-room engine (764,192,583 nodes), which the cold audit named as the
weakest link beneath `a(6) >= 869` and therefore beneath everything above it. If Pro confirms
Lemmas 1–3, this is a **second, structural proof of that stratum**, and verifying L1–3 becomes
the highest-value certification task in the campaign.

### 8.27.4 Deviations from an independent estimate

A max-effort advisor computing the same table got 5 (not 6) survivors at the paranoid row and 17
(not 25) at `c = j, delta = 4`. The two load-bearing rows — `delta = 3` empty at `c = j`, and the
six named ties at `c = 0` — reproduce **exactly**, including the identity of all six cells. The
discrepancies are recorded rather than reconciled; they most likely come from a different
treatment of which cells count as open, and they do not touch any conclusion.

## 8.28 Pro's six-tie certificates: conclusion confirmed, one argument replaced  [V]

Pro delivered (a) the exact anomaly ledger, (b) a canonical revisit counterexample, and (c)
finite certificates killing all six `j = 0` `delta = 4` ties. Audit results:

### 8.28.1 Verified
- All nine maximizing-chain counts `1,1,1,2,2,20,28,4,2` (`B = 0,2,4,7,8,9,10,12,14`) reproduced
  by an independent enumerator. This matters: a false `0` from an incomplete enumeration is the
  port_enum failure mode, and five of six ties die on such zeros.
- Five ties die at chain-junction level (`Delta = 14,13,12` on support-disjointness, `Delta = 11`
  with all 4 disjoint orientations at boundary weight 6, `(2,2)` with no second weight-4 junction).
- The revisit counterexample: four boundary weights exactly 3, blocks 2 and 4 sharing loop
  `1:[23456]` with disjoint supports of sizes 3 and 1, no intermediate windows, 18 classes = 108
  vertices. **`eta_rev >= 1` survives normal form with `x = 0, beta = 0`**, so the `c = j` ledger
  is valid only on the `eta_rev = 0` sector and **`delta = 3` is REOPENED** (6 revisit-sensitive
  cells, matching our enumeration exactly including `x = 0`).

### 8.28.2 REFUTED: the eight-class covering certificate for `(1,3, s=7, Delta=8)`
The certificate counts a class as needing a fresh marked loop when it lies outside the union of
macro **supports** (92 classes, leaving 28). But the covering condition (§8.10, `k_C <= mu(C)`)
counts entered **loops** containing `C`. The 20 boundary loops are class-disjoint and their full
class sets cover 100, so only **20** classes have `mu(C) = 0`, and 4 of the 8 certificate classes
already lie inside entered loops. An exact set cover shows **4 loops suffice** against **7**
available (`v - kappa = 27 - 20`). No contradiction. Mechanism confirmed on Houston: all 29
entered loops serve 5 distinct classes each.

### 8.28.3 REPAIRED: the cell dies by the §8.18 extra-loop test
§8.18 already tracks hidden classes correctly: `hidden = 4(v - kappa) = 28`, matching. Each
component's first extra loop must have profile `(4,1)` (parent class in a support; no second,
since `beta = 0` forbids the cycle and components partition class vertices); a `(5,0)` loop
touches no support so cannot root a subtree. Profile distribution against this support union:
`(0,5):64 (1,4):32 (2,3):28 (3,2):8 (4,1):4 (5,0):8`. At most 4 roots exist, and 7 admissible
extra loops cover at most **23 of 28** hidden classes. **Dead, margin 5.**

So **any 871 has `j >= 1`** stands, on our argument rather than Pro's. Checker:
`src/audit_pro_ties.py`. Open cells: **50** = 6 (`delta=3` revisit) + 44 (`delta=4` anomalous).

## 8.29 The endgame phase: F2 proved, the frontier made uniform, and 871 closed after a two-cell frontier

Everything in this section postdates §8.28. The campaign changed character here: it stopped being
blocked on theorems and became blocked on finishing a computation.

### 8.29.1 F2 is proved, and it settles everything below `delta = 2`  [V steps]

Pro proved F2 (`3Delta + 4delta + 5(j-beta) >= 20`) via an **exact tree-chain lemma**
`N <= 4(D+1)` for a chronological chain of one-block incidence trees joined at exact weight-3
boundaries. Its finite steps are verified in `src/verify_f2_proof.py`:

- **TC1** — `Q`-orbits are exactly 180 of size 4, so a run of full components has length `<= 4`.
- no improper skip in a full component: `genLoop(y)` and `genLoop(shift y)` share exactly **two**
  rotation classes for all 720 `y`, so the skip closes an alternating 4-cycle and forces
  `beta_H >= 1`.
- **TC2** — after a four-full run the six possible incoming boundary loops share **exactly the
  profile `(3,3,5,5,5,5)`** with the preceding class union of size 20, for all 720 states, hence
  the next component has `Delta_H >= 3`.
- step 3 algebra: `4(D+1) - (4m+t+4) = 4D-4m-t >= 7t >= 0`.

F2 is **independent of the reset theorem**, and at `delta = 2` it kills every filter cell F1 kills
plus two more — so the unverified auxiliary-graph step 5.4 left the critical path. It also kills
**every `delta <= 1` cell**: `(0,1)` gives `kappa = 20 + Delta > 4(Delta+1)` for all `Delta <= 5`,
`(1,0)` gives `24 > 8`, `(0,0)` gives `24 > 4`. The last anomaly branch, `(1,0,0,1)`, closes because
`s = Delta = 0` forces `beta = 0`, `B - kappa = 1` puts one component in two blocks, removal leaves
`<= 3` packets each capped at 4, so `kappa <= 13` against `kappa = 24`.

**Consequence: `a(6) >= 869` and `a(6) >= 870` are proved arithmetic with no search anywhere in
them**, and the single-engine 764-million-node `(0,1)` sweep that had been the campaign's long pole
is retired.

### 8.29.2 The `j >= 1` coverage theorem, and the negative that bounds it  [V]

**Root-transversal (`src/root_transversal.py`).** Root one loop `r_H` per component; let `S` be the
classes selected *through* those roots and `R` the complement. There are exactly `v - kappa =
s - beta` non-root loops and every class in `R` has a selected incidence to one of them, so
feasibility requires `tau(R) <= s - beta`, with a fractional-packing dual as a machine-checkable
certificate. It reproduces the `j = 0` kill exactly: `|R| = 28`, `tau(R) = 8 > 7`, largest
independent subset 8 — recovering the eight-class certificate as the independent-set special case.

**But coverage alone cannot finish.** Pro constructed explicit incidence-forest skeletons for all
six `delta = 3` cells attaining `tau(R) = s` with **equality**, five with all roots in one fiber. So
no theorem depending only on the design, complete `E_H`, root fibers, `(l,s,Delta,beta)` and the
cover number can eliminate those cells. The missing ingredient is ports, chronology, skip precedence
or support.

### 8.29.3 The outer-`K_6` change of coordinates  [V-2impl]

The marked-loop design **is** the directed-5-cycle / arc incidence structure of `Gamma`, the
nonbacktracking directed-edge graph of `K_6` (`src/outer_k6.py`). Verified: 30 vertices, 120 arcs,
in/out-degree 4, exactly **144** directed 5-cycles, each arc in exactly **6**, pairwise block
intersections `{0:8856, 1:1080, 2:360}` identical to the design, `F_2` code `im(A) = [120,82]` with
dual dimension 38, and `spec(A A^T) = 0^38 2^10 5^16 6^10 8^10 9^16 14^9 18^10 30^1`. Pro then gave
an explicit incidence isomorphism checked on all 720 flags.

Two corrections. **`Gamma` has girth 3, not 5** — 40 directed 3-cycles and 90 4-cycles — so the
`l = 1` conclusion survives (5 has no partition into parts `>= 3` but `(5)`) while nothing extends
upward: mass 10 admits five partitions, mass 15 seventeen. And the **outer-twisted `S_6`
equivariance is not proved and likely misstated**: the stabilizer of an oriented rotation class is
`C_6` (abelian) and that of a natural `Gamma`-arc is `S_3` (nonabelian), non-isomorphic, so no
automorphism of `S_6` bridges them.

**`l = 1` pentad theorem.** `d = mu - 1` is a nonnegative integral circulation of mass `5l`; at
`l = 1` it must be a single directed 5-cycle, i.e. a marked loop `Z`, so `mu = 2` on `Z` and 1
elsewhere: every split and every omission sits on one pentad. Three-way confirmed, with 144 pentads,
8,780 covers per pentad, 1,756 `C_5`-orbits, an 8,390/390 split, and the cross-check
`(5/6) x 10,068 = 8,390` against the exact 24-loop cover count (10,068, verified in
`src/verify_872_saturated.py`).

**The 31/32 orbit question is resolved: both are right** (`src/verify_action.py`). They count orbits
of two different `S_6` actions, both automorphisms of the design — original symbol relabeling
transported through the isomorphism (arc stabilizer `C_6`) gives **32**; natural `K_6` vertex
relabeling (`S_3`) gives **31**. Only symbol relabeling preserves the physical dynamics: verified
exhaustively, `g(shift p) = shift(g p)` and `g(tau2 p) = tau2(g p)` over all 518,400 pairs plus
metric preservation, zero failures. **Quotient routes by 32, never 31.**

### 8.29.4 The uniform anomalous-kernel theorem  [V-2impl]

For every component `sigma_H = |L_H| - 1 + beta_H`, and `sum_H sigma_H = s`, so

```
|L_H| <= s + 1 - beta_H        |E_H| <= 5(s+1-beta_H)        |C_H| <= 4s + 5 - 5*beta_H
```

— cyclic components are *smaller*. Globally, with `A` the anomalous colours: at most `j` colours,
`2j - beta` block occurrences, `4j` physical ports, `2j - beta + 1 + x` clean-chain slots, and
`sum_{H in A} |L_H| <= s + j - beta_A`. Crossing words such as `H,K,H,K` are carried by the colour
labels and need no separate case.

Confirmed by Sol#3 at **zero failures over 1,419,277 components with 69,532 tight**, and spot-checked
on all 11 of our witnesses. **The whole remaining frontier is one algorithm parameterised by
`(s, j, x, beta)`.**

### 8.29.5 Four negatives that redirected effort  [V]

- **No non-interleaving theorem.** `c = 2j` is locally sharp: a 7-block first-occurrence route has
  `Delta = beta = J_int = x = 0` with `eta_rev = j = 1`, and removing the revisited colour leaves
  three clean packets. This falsifies `eta_rev <= Delta`, `eta_rev <= beta + x + J_int`, and
  "`x=0` with a revisit forces a second paid resource".
- **Reuse-determinacy is FALSE** — 1,052 phase resets among 3,939 revisit events on complete `n=5`
  `delta=3` data. Our ledger never used `c=0` pricing, so no count moved.
- **No phase transport** (`src/verify_phase_transport.py`). A transfer induces a map on `Q`-orbits
  iff it normalizes `<Q>`; `|N_{S_6}(<Q>)| = 16` and no nontrivial `P^q` lies in it, with
  `P^2(123456) = 156234` against `P^2(Q·123456) = 163245` in different orbits. Only the exact break
  state, the physical exit and the shared colored context survive.
- **Fibers are priced and closed.** The design is resolvable (24 loops per marker partition the 120
  classes, 6/6) and `P`, `Q` fix `z_1` while `J` moves it — but the marker is pinned only across
  weight-3 junctions between **full** components, and even then only in the unrevisited sector (552
  full-to-full changes on 174,547 words, all revisit-paid). The exact price is `c <= Delta` and it is
  sharp, so fiber count cannot filter cells with `Delta` from 2 to 14 against six fibers.

### 8.29.6 The `s = 1` theorem  [L, metric]

At `s = 1`, `sum_C (deg C - 1) = 1`, so exactly one class has selected degree 2. A genuine improper
transition needs three distinct selected generators `x, y, shift(y)` in one class, hence degree
`>= 3` and surplus `>= 2` — contradiction. Therefore

```
s = 1  =>  every weight-2 transition is proper,  beta = 0,
           exactly one two-loop component, all others singleton loops.
```

This held across all seven cells that were open when the theorem was applied:
**no exceptional `E_(a,b)` transfers exist there at all**, and every one-block component has the
exact interval-macro interface in the unrestricted metric model, so certificates need no
canonicalization.

It made `(2,1) s=1` a finite proper-path-cover calculation, and that calculation is **zero**:
`F_4(4) = 22 < 23` kills the one-component-in-three-blocks pattern, `F_5(1) = 20 < 22` forces
`d_A in {0,1,2}`, and 176,079 eligible `C_0` chains against 1,147,992 oriented second-kernel trials
give no residual route. **Metric-UNSAT.**

### 8.29.7 Every 872 is saturated and reset-extremal  [V]

`src/verify_872_saturated.py`. At `delta = 5` there are 196 confinement cells and F1/F2 kill **none**
of them, but the reset bound `kappa <= 4(e+1)` leaves only `Delta = 0` cells — and leaves every one
at **exact equality**, `kappa = 24 - 4l = 4(e+1)`, which also forces `beta = 0`. Survivors by
`(e,l)`: `(0,5)`:1, `(1,4)`:2, `(2,3)`:3, `(3,2)`:4, `(4,1)`:5, `(5,0)`:6.

So **every length-872 superpermutation is saturated, has `beta = 0`, and is extremal for the reset
bound.** Our census populates only the first three strata (21,647 / 397 / 18). Tractability inverts
with `s`: `(5,0)` has `s = 0`, so every component is a single full loop and the entered-loop set must
be one of the **10,068** exact 24-loop partitions — the never-populated strata are the *easiest* to
settle, not the hardest.

### 8.29.8 Scope: canonical cell kills suffice for rungs  [L]

Any superpermutation can be replaced by its first-occurrence representative without increasing
length; the representative may land in a different `(e,l,s,B)` cell but stays on the same or a lower
rung. **Eliminating every canonical cell at a fixed length eliminates every string of that length.**
Metric promotion sharpens the per-cell statement and cleans the archive but is not logically
required for a global lower bound. The ladder's "canonical objects only" tag is therefore a per-cell
caveat, not a weakening of the rungs.

### 8.29.9 Historical frontier snapshot before the completed Sol-B closures

At this checkpoint there were **209 cells; 166 dead, 43 open**, and `a(6) >= 870`
was unconditional and all-objects. These figures are retained as dated history, not as
the current ledger state.

At that time, `a(6) >= 871` still needed **two** cells: `(2,1)` at `s = 2, 3`,
both `j = 2`, `x = 0`, `kappa = 23, 22`.
`(1,2)` `s=1,2,4` fell to the four-port three-chain certificate (`s=1` metric, `s=2,4` canonical) and
`(2,1) s=1` fell metrically.

At `delta = 4`, `(1,3)` `s = 12, 13, 14` fell to the same certificate run at the **high-`s`** end,
where capacity restricts `Delta_A` enough to discard the repeated component's support entirely. The
support-free relaxation first admits residuals at `s = 11` and `s = 10`, which is where actual
incidence support had to be restored. The later mandatory-incidence refinement did restore it and
killed both cells; see §8.29.10.

**Historical cost estimate, corrected.** Sol-B measured `(2,1) s = 3` across all 1,756
cover orbits: total **622,185,073** states, per-orbit min 95,561, median 311,708.5,
mean 354,319.5176537585, max 2,138,876. Orbit 0 costs 1,813,764, **5.12x the mean**,
so the earlier 8.79-billion estimate was 14.1x too high for this cell. The then-current
count of 26 open `x = 0` cells meant two `delta = 3` cells plus 24 `delta = 4` cells.
Multiplying 26 by the `s = 3` cost to get about 16.2 billion was only a scale
illustration; it was not a justified cross-cell forecast.

### 8.29.10 Current synchronized state: rung 871 established  [receipts + L]

The two historical blockers now have complete exact whole-factor closure negatives.
For `s = 2`, the exact `1,756 x 80 = 140,480` rectangle is all UNSAT with zero
accepting states, **1,416,575,257** reachable states and 1,237,302,711 successor arcs;
the owner and separately written streaming verifier agree. For `s = 3`, the exact
`1,756 x 40 = 70,240` rectangle is all UNSAT with zero accepting states,
**622,185,073** reachable states and 526,442,013 successor arcs. The binding evidence is
`runs/solb_3/s2_j2_x0/final_cell_receipt.json` and
`runs/solb_3/s3_j2_x0_euler_closure_certificate_audit.json`.

Thus all 60 `delta = 3` cells are dead and **`a(6) >= 871` is established**. Some
earlier `delta = 3` cells are canonical-only, so the global conclusion uses the
first-occurrence promotion of §8.29.8; accordingly the rung's effective ledger tier is
`L`, while the dependency aggregation itself is `V-orch`.

After the separate `(1,3)` `s = 11,10` mandatory-incidence kills and the exact
`s=9,j=1` closure of §8.30.8, the ledger read **209 cells; 171 dead, 38
open** (superseded: §8.33 records the one-hole/maximal-split kills taking it
to **173 dead, 36 open**). All open cells are anomalous `delta = 4` cells. The live
`delta = 4`, `x = 0` count is **21**: 8 at `l = 3` (`s = 1..8`), 9 at
`l = 2`, and 4 at `l = 1`.
The count timeline is therefore 26 before the two rung closures, 24 at the
`SOLB_3_REPORT.md` cutoff, 22 after the later support kills, and 21 after
the named `s=9` candidate was closed.

## 8.30 `a(6) >= 871`, and the frontier reduced to 38 cells  [V computation; L promotion]

### 8.30.1 The rung  [V-orch computation; L effective]

The last two `delta = 3` cells fell to exhaustive closure: `(2,1) s = 2` at 140,480 kernels and
`s = 3` at 70,240, with a decisive closure of **1,416,575,257 reachable states, 1,237,302,711
successor arcs and zero accepting states**, canonical checkpoint `9d99f4e5...`, owner and
independent verifiers agreeing and a full independent streaming verifier passed.

**`a(6) >= 871`.** Published bounds were `867 <= a(6) <= 872`; internally we now have
`871 <= a(6) <= 872`, so `a(6)` takes one of two values and **38 cells decide it**. Nobody has
claimed this rung before and this campaign retracted it once.

The last 23 `delta = 3` cells died four different ways: 17 priced cells by the safe anomaly ledger,
three `(1,2)` by Pro's four-port three-chain certificate, `(2,1) s=1` metrically via the `s=1`
theorem, and the final two by closure.

Worth recording as process: the redundant port-prefix census was stopped 123,199 records short and
flagged `STOPPED_REDUNDANT_NON_CLAIMING` with `partial_port_census_is_not_used_as_a_negative =
true`. Partial work was not laundered into evidence.

### 8.30.2 What remains

**38 cells.** By `x`: 21 / 13 / 4. By `j`: 21 / 13 / 4. By family: `(1,3)` 8, `(2,2)` 18,
`(3,1)` 12. Only three are not explicit-state feasible — `(1,3)` `s = 1,2,3`, needing a mass-15 ZDD
or column generation.

Pro's standard `pipeline.py self-test` runs in **44 seconds** and reproduces
the known kills. Its 41-cell manifest is identical to our independent
enumeration, cell for cell. The local archive needs two qualifications: no
ZIP is present, so the brief's external ZIP hash cannot be rechecked here;
and 45 of the 46 entries in `CHECKSUMS.sha256` match, with only the
self-entry failing because it records the empty-file digest for the
nonempty checksum file. Important scope correction from Pro, volunteered:
the bundle contains **no generic R2/R3 solver** — the specialised verifiers,
caches, manifest and a plugin interface exist, but the
arbitrary-`(s,j,x,beta)` kernel solver is ours to build.

### 8.30.3 The `Gamma` isomorphism is now verified  [V-2impl]

From Pro's explicit map: **incidence preserved on 144/144 loops = 720/720 flags**, with `point_map`
and `loop_map` both bijections (`src/verify_gamma_iso.py`). This was tier `L` and everything in the
`Gamma` picture descends from it — the `l = 1` pentad theorem above all.

### 8.30.4 The `l = 2` census reproduced  [V-2impl]

Enumerating nonnegative integral circulations of mass 10 on `Gamma` by its five cycle-length
partitions — over 40 three-cycles, 90 four-cycles, 144 five-cycles, 480 six-cycles, 1,440
seven-cycles and 34,164 ten-cycles, deduplicated by vector — gives **216,324**. Applying the parity
condition `q mod 2 in im(A)` leaves **exactly 14,400**, matching Pro and SOL-B, with maximum arc
multiplicity 3.

**The parity condition does 93% of the filtering.** It is not decorative: an engine that omits it
over-counts by 15x. The mass-15 analogue for `l = 3` is not yet done and
underpins the remaining eight `(1,3)` cells.

### 8.30.5 Every object we hold has `j = 0`  [V-orch]

Measured across 4,414 sampled census 872s in all three populated strata, plus Houston and our 873:
**`j = 0` and `beta = 0` on every single one.**

Every one of the open cells has `j >= 1` — forced, since the six-tie certificates proved any 871
has `j >= 1` (§8.28). So a hypothetical 871 would be structurally unlike every object this campaign
has ever held, at any length. Whether that is evidence or an artefact of how the census was
generated is open, and has been put to Pro. If `j >= 1` objects are genuinely absent at `delta = 5`,
where there is slack, that is a prior against their existing at `delta = 4`, where there is none.

### 8.30.6 Where an 871 would live

Asked directly, Pro named `(1,3) s = 9` — `Delta = 6`, `kappa = 18`, `j = 1`, `x = 0`, both `beta`
branches admissible. His reasoning: `(1,3)` is the closest 871 profile to the `l`-heavy 872
population; it needs one anomalous colour and no long connector; `s = 10` produced the only
surviving port-level configuration in the campaign and died solely on a mandatory-support collision
(verified here — its two full boundary loops each need all five class incidences and all ten were
already claimed by the clean chains); and `s = 9` permits `Delta_A = 2`, the smallest change capable
of repairing exactly that collision. He was explicit this was not evidence
of nonemptiness. Section 8.30.8 records its exact canonical UNSAT result.

### 8.30.7 Open problems, honestly

Mathematics: Pro has now supplied an L-tier connector-separator theorem and
a complete multi-hole/cyclic kernel specification.  They remove the two
stated mathematical gaps but are not yet independently promoted here.  The
mass-15 `l = 3` census for the remaining eight cells is still unverified.

Implementation: the generic fail-closed R0/R1 **filter** has landed and
passes its obligation self-test, but the complete R0 candidate producer is
explicitly unwritten.  The separator reference join and general kernel
specification likewise need census integrations.  Pro confirms that one
mass-15 entered-loop/multiplicity ZDD can serve all nine `s=1..9` queries,
with the now-dead `s=9` cell becoming a regression query rather than a
separate construction.

Verification debt: `x = 1` engine output is aggregate-only; 10 `s = 0` cells remain single-sided;
35 priced cells sit at tier `L`. **With all 38 remaining cells UNSAT, `a(6) = 872` would still rest on four
`L`-tier lemmas** — `pro-L1`, `scope:canonical-suffices`, the anomaly ledger's H2, and reset step
5.4. The publication tier is a decision to take deliberately, not to discover at the end.

### 8.30.8 The named `(1,3) s=9` candidate is exact canonical UNSAT  [V computation, L reduction]

The target was

```text
e1_l3_s9_j1: Delta=6, v=27, R=129, B=19, x=0, beta in {0,1}.
```

The `beta=1` branch dies at capacity:
\[
F_2(6)=17<18
\]
clean components.  For `beta=0`, capacity leaves
`d_A=0,1,2`, with respectively 177, 54, and 18 exact three-slot layouts.
The mandatory-incidence R1 census has **37,258 / 0 / 0** survivors.  Every
`d_A=0` identity is then replayed in a deterministic, gap-free checkpoint
over anomaly-tree sizes 1 through 10.

The exact all-size R2 aggregate has 27,221 structural keys, 10,037 cache
hits, 30,009 unique and 40,480 multiplicity-weighted tree components, 9,259
unique loop masks, 3,872,135 unique and 12,645,430 multiplicity-weighted
metric two-path covers, and 40,480 fixed-start covers.  **None** has both
remaining ports of weight three: four-port completions, R3 candidates, and
accepting states are all zero.  R3 is therefore vacuous.

The production engine ran uncapped through Pro's `pipeline.py run-all`
interface.  A separately written verifier reconstructed all permutations,
classes, loops, macros, R1 identities, tree subsets and exact two-path
covers, and streamed all 37,258 checkpoint rows in identity-and-mask
lockstep.  The first full verification failed closed: its cache key retained
raw `clean_loop_mask` after projecting that information into the eligible
loop set, spuriously splitting exactly 1,190 classes and producing 28,411
rather than 27,221 structural keys.  Removing only that redundant coordinate
gave the mathematically sufficient key
`(clean/allowed classes, eligible loops, second loop)` and reproduced every
owner aggregate.  No negative was accepted before the corrected full rerun
passed.

The strict content-addressed receipt is
`runs/solb_4/production/final/final_receipt_f8747d2a6298d59902160b09e367ef965e97751722d1eb97f9bc52cba5684250.json`.
Its SHA-256 is its filename digest.  The cell is recorded as canonical-only
at effective tier `L`: the finite work is verified here, but the clean-macro
reduction still depends on Pro's L1/L3 normal-form lemmas and the obligation
hierarchy.  Consequently this result removes one frontier cell but does not
move the rung beyond `a(6)>=871`.

The next `x=0` cell by increasing kernel size is `e1_l3_s1_j1`.
Its sole `beta=0` branch has `Delta=14`, `kappa=26`, three clean slots,
25 clean components, and a two-loop anomaly cap.  Capacity kills
`d_A=5..14` because `F_3(9)=24<25`.  A first exact, explicitly nonclaiming
kernel-frontier pass has enumerated 988 normalized one/two-loop, two-path
kernels over `d_A=0..4`; the missing mass-15 ZDD/column-generation
clean-side join keeps that next cell at `UNKNOWN`.

## 8.31 The `s = 9` zero, and H2 falls  [V / open]

### 8.31.1 `(1,3) s = 9` is exact canonical UNSAT  [V-2impl]

Pro's named 871 candidate is empty. Both `beta` branches closed; **37,258 R1 survivors exhaustively
replayed; 12,645,430 candidate metric covers; zero four-port completions**; owner and independent
verifiers agreeing; checkpoint gap-free (indices 0–37,257, zero duplicates, ordered identity
`f72d72ea...`). `R3_status = VACUOUS`, and `size10_calibration_not_used_as_negative = true` — the
calibration configuration is explicitly barred from carrying evidentiary weight.

**209 cells, 171 dead, 38 open** *(at the time; now 173 / 36 — §8.33)*.

Pro had stated his criterion *before* the result: a strong `s = 9` zero after exact kernels would
move him from "`s = 9` is the named candidate" to **"no individual cell has positive structural
evidence"**, and would make the `s = 10` configuration look "less like the edge of a real basin and
more like the closest point of an infeasible port manifold." That criterion is now met. He also
directs that the remaining sweep be ordered by **measured R0/R1/R2 residual counts**, not
mechanically by descending `s`, and that the posterior for the whole `(1,3)` family drop materially
rather than transferring to `s = 8`.

### 8.31.2 The H2 alert, and its resolution: `H2'`  [RESOLVED — ledger restored]

**The alert.** Pro wrote *"Old H2: do not prove it; it is false as stated"* and *"No final result
should be stated conditional on old H2"*, having earlier written **"The anomaly ledger requires
H2."** That lemma carries `cellclass:d3-priced` (17 cells) and `cellclass:d4-priced` (18 cells) —
35 cells recorded as dead, 17 inside `a(6) >= 871` — so the ladder demoted the rung automatically
and we stopped claiming it. The precise worry was that `F_r(D)` is built from `M(B)`, computed over
**interval macros**, while the catalogues show exceptional clean components (25 of 882 at
`sigma = 2`, 357 of 14,999 at `sigma = 3`) carrying improper transitions and exits outside `P^q`.

**The resolution.** Pro withdrew the blanket correction. He had conflated two statements:

| | |
|---|---|
| **False** | `beta_H = 0, t_H = 1` ⟹ `H` is an interval macro, for an *arbitrary metric* path |
| **True (`H2'`)** | *first-occurrence canonical*, `beta_H = 0`, `t_H = 1` ⟹ `H` is an interval macro |

The 25 and 357 exceptional records refute the first. **They do not touch the second**, and the
second is exactly what the anomaly ledger consumes.

**The proof turns on choosing the earliest improper transition** — this is where the earlier attempt
went wrong. Let the earliest one have physical source exit `u`, and put `y = shift(u)`,
`z = shift(y)`. First-occurrence normal form forces `y` to be old; with `t_H = 1` its arc lies
earlier in the same block. At that earlier moment `z` was *not* yet old, so that transition was
forced **proper**, to `h(z)`. Follow the block from `h(z)` to the first later arc in `z`'s rotation
class `C`: the incidence witnesses give a path in `D(H) \ {(C,L)}` from loop `L` to class `C`, and
the selected generator `z` *is* the incidence `(C,L)`. Adding it closes a cycle, so `beta_H >= 1` —
contradiction. The metric exceptions evade this precisely because their **earliest** improper
transition is a *forward* skip, legal metrically and forbidden canonically; the later backward skip
only becomes available because the forward one created the chronology.

**Verified here at `sigma = 2`.** Pro's audit script reproduces exactly: 25 exceptional records with
deficiency distribution `1,2,3,4,5,4,3,2,1` over `Delta_H = 4..12`, every one carrying skip-old
pattern `(forward, old)`, and the decisive predicate

```
all_skips_old = 0
```

so **none of the 25 is first-occurrence clean**. A record in which every skipped selected generator
were old would yield an incidence-cycle witness by the construction above and break the theorem;
there are none. `sigma = 3` runs the same predicate over the 357 as an independent test of a
prediction Pro did not himself audit.

**Consequences.** The ledger bound `kappa <= h + F_{1+a+n4}(Delta_clean)` stands with **no change of
arithmetic**, and `table:M` needs **no recomputation** — the effect of exceptional records on the
canonical `M(D)` is not "statistically small" but structurally absent. On a canonical path an
exceptional transition is either excised (its skipped generator was made old in an earlier block, so
`t_H > 1`) or noncanonical (earliest skip forward); it never enters an `M(D)` packet.

**What stays retracted.** `M(D)` bounds every *unrestricted metric* chain — unproved, not to be
used. So the 35 cells are **canonical-cell UNSAT**, not arbitrary-metric-cell UNSAT, which is how
this ledger already recorded them (`dead_for: canonical-only`). Via `scope:canonical-suffices` that
is sufficient for the rung. An individual-cell metric theorem would need an enlarged table
`M_met(D,S)` graded by deficiency *and* local surplus, since exceptional records consume positive
surplus and one extra record can change an extremal chain.

**F1 and F2 never depended on this.** Pro warned our dependency graph might be over-connected
beneath them; checked, and it is not — `lemma:F1F2` rests on `lemma:reset-steps` and
`lemma:F2-proof`, neither of which reaches `table:M` or the anomaly ledger. The over-connected claim
was in our brief's prose ("F1, F2 and the tie certificates all consume it"), not in the ledger.

`rung:870` does carry a direct `table:M` edge, but that route is redundant: every `delta = 2` cell
under it also dies by exhaustive metric search (`cellclass:e0-d2` two engines, `cellclass:d2`
two-way on `beta = 0` plus `gap:d2-beta1`). So `a(6) >= 870` is unaffected either way.

**Terminology to fix in the archive** (Pro's request): "canonical" in the local catalogue discussion
meant `S_6`-normalized under relabeling, *not* first-occurrence canonical. The two must be named
differently wherever the old-permutation predicate was not actually imposed.

### 8.31.3 The other three `L`-tier lemmas are discharged  [L, written]

Asked which of the four he would write in F2 style, Pro refused to leave any as a standing
hypothesis:

- **First-occurrence normal form** — a short theorem. List permutations by first-occurrence
  position; `wt(pi_i, pi_{i+1}) <= t_{i+1} - t_i`; overlap-concatenation gives a superpermutation of
  length `n + sum wt <= |S|`; minimality forces termwise equality, so every internal bridge
  permutation occurred earlier.
- **Canonical-to-all-object scope** — a paragraph: a minimum-length counterexample canonicalises
  without increasing length, so excluding all canonical paths up to `L` excludes all strings up to
  `L`. Present as minimal-counterexample induction, and state explicitly that the transformation is
  **rung-preserving but not cell-preserving**.
- **Reset step 5.4** — graph bookkeeping: a left-to-right scan of the block sequence is literally a
  walk through the auxiliary phase graph visiting every phase, hence connected; the edge count gives
  `q - 1 <= h + eta`.

Recommended proof stack: two theorems, one certified catalogue replacing H2, and the finite cell
enumerations.

### 8.31.4 The separator layer, and mass-15 by direct enumeration  [L]

The separator factorisation shipped as a frozen v3 interface with a reference join engine, an
independent replay checker, four JSON schemas and 75 internal checksums. Anomalous component data
live once in `branch.json`, so a colour spanning a separator can never be independently realised on
its two sides. Containment is layered: a branch zero is `UNSAT` only with `complete = true`, matching
`candidate_count`, matching `records_sha256`, matching branch hashes and an empty join; a cell zero
additionally requires a complete outer branch list — which at `x = 2` must include **both**
compositions `[5]` and `[4,4]`.

**Mass-15 needs no ZDD for the outer census.** Pro's directed simple-cycle counts for `Gamma` are
40 / 90 / 144 / 480 / 1,440 / 4,230 / 11,880 / 34,164 / 92,160 / 228,840 / 579,600 / 1,412,640 /
3,211,152 for lengths 3–15 — the first six matching our own exactly (§8.30.4) — giving exactly
**110,126,456** raw cycle-multiset tuples across the 17 partitions. Pack into 120 three-bit
coordinates, apply `d mod 2 in im(A)` *before* writing, hash-shard, external-sort, dedupe, and
quotient under the **twisted symbol action**, not the natural `Gamma` action. ~5.3 GB worst case;
a routine C++ job giving the family ZDD an independent ground-truth outer list.

### 8.31.5 The R0 provider exists, covers 4 cells, and its completeness is unverified  [open]

Written against Pro's schema; passes the acceptance gate exactly — `s=11`: 1576 → 0 R0 → 1576 R1 → 0
residuals; `s=10`: 2448 → 0 → 2448 → 0; `s=11` `dA=1,2` empty; `s=10` `dA=1` giving 5,300;
`s=12,13,14` giving 19,440 / 12,960 / 2,160. It covers only `(1,3,1,0)` at `s in {5..8}` and
**refuses the other 34 families with `complete=False`**, so the filter returns `UNKNOWN` and cannot
emit a false `UNSAT`.

Swept through the unmodified filter, resolved by generation stratum `(beta, d_A)`:

| cell | `(0,0)` | `(0,1)` | `(0,2)` | `(0,3)` | `(0,4)` | total | R1 kills | residuals | verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `s=9` | 752 | 0 | 0 | – | – | 752 | 752 | **0** | **UNSAT** |
| `s=8` | 3,280 | 6,630 | 0 | 0 | – | 9,910 | 3,280 | 6,630 | UNKNOWN |
| `s=7` | 3,808 | 3,236 | 244 | – | – | 7,288 | 3,808 | 3,480 | UNKNOWN |
| `s=6` | 3,488 | 5,102 | 0 | 0 | – | 8,590 | 3,488 | 5,102 | UNKNOWN |
| `s=5` | 6,608 | 5,620 | 866 | 0 | 0 | 13,094 | 6,608 | 6,486 | UNKNOWN |

**R1's entire contribution at `s = 5..9` is the single theorem "`d_A = 0` is infeasible".** Across all
five cells and 17,936 conflicts, the kill set is *exactly* the `d_A = 0` stratum and the residual set
is *exactly* the union of the `d_A >= 1` strata — no exceptions in either direction. Two consequences:

1. **The apparent non-monotonicity is not a defect.** The residual count is not a filter yield; it is
   the size of the `d_A >= 1` strata, governed by clean budget `Delta = 15 - s` traded against loop
   budget `N = 26 - s`. Those trends oppose, so a non-monotonic product is what the geometry
   predicts. Layout counts *are* strictly monotone — `(702, 525, 378, 264, 177)` at `d=0` and
   `(322, 225, 150, 97, 54)` at `d=1` — which is the quantity that ought to be monotone. The two
   extremes are neighbours (`s=8` yields 68 candidates per `d=1` layout, `s=9` yields none), and that
   is where the geometry turns over, not where a bug would sit.
2. **It sharpens the completeness question rather than settling it.** Since R1 never touches `d >= 1`,
   an under-generating producer *in those strata* would be invisible to the filter. That is precisely
   the stratum `crosscheck_dge1` re-enumerates.

**`s = 9` is a third ground-truth agreement.** The provider plus Pro's unmodified filter returns
`UNSAT` for `(1,3) s=9` — the cell Sol-B independently killed by exhaustive closure over 12,645,430
covers. Unlike the `s=10,11` gate cells this is an *open* cell of exactly the shape being swept. (The
752 candidates and Sol-B's 37,258 R1 survivors are different granularities and are not comparable
counts; the agreement is at the verdict.)

#### Completeness at `s = 6, 7, 8, 9`: verified  [V-2impl]

`crosscheck_cell` re-enumerates each stratum *without* the production prefilter — every
port-and-disjointness-legal triple is built and judged **solely by Pro's unmodified filter** — and
demands that the accepted multiset equal the production stream exactly. Layout enumeration is
separately checked against an independent iterative DP. Both cells pass:

| cell | stratum | production stream | independent legal triples | oracle-accepted | match |
|---|---|---:|---:|---:|---|
| `s=9` | `(0,0)` | 752 | 752 | – | ✅ |
| `s=9` | `(0,1)` | 0 | 10,277,280 | **0** | ✅ |
| `s=9` | `(0,2)` | 0 | 1,192,320 | **0** | ✅ |
| `s=8` | `(0,0)` | 3,280 | 3,280 | – | ✅ |
| `s=8` | `(0,1)` | **6,630** | **12,485,880** | **6,630** | ✅ |
| `s=8` | `(0,2)` | 0 | 1,296,000 | 0 | ✅ |
| `s=8` | `(0,3)` | 0 | 181,440 | 0 | ✅ |
| `s=7` | `(0,0)` | 3,808 | 3,808 | – | ✅ |
| `s=7` | `(0,1)` | 3,236 | 15,619,392 | 3,236 | ✅ |
| `s=7` | `(0,2)` | 244 | 1,270,512 | 244 | ✅ |
| `s=7` | `(1,0)` | 0 | 114 | 0 | ✅ |
| `s=6` | `(0,0)` | 3,488 | 3,488 | – | ✅ |
| `s=6` | `(0,1)` | 5,102 | 16,556,652 | 5,102 | ✅ |
| `s=6` | `(0,2)` | 0 | 1,848,528 | 0 | ✅ |
| `s=6` | `(0,3)` | 0 | 202,176 | 0 | ✅ |

`s=9 PASSED in 1009.7s`, `s=8 PASSED in 1269.1s`, `s=7 PASSED in 1627.2s`,
`s=6 PASSED in 2523.4s`. Over 55 million independently constructed legal triples across the four
cells, and the oracle's accepted set equals the production stream exactly every time — including
`s=7 (0,2)`, the only nonzero non-`d=1` stratum, and `s=7 (1,0)`, the only `beta = 1` stratum that
generates at all.

This **does** reach the stratum that was in doubt, and it settles the `s=8` anomaly. The `d=1` bump
is real: out of 12,485,880 legal triples the filter accepts exactly 6,630, exactly the set the
producer emitted — not one candidate over or under. Under-generation at `s=8 d=1` is excluded, and
`s=9`'s emptiness at `d=1,2` is confirmed against 11.5M independently constructed triples rather
than assumed.

**Residual gap.** The cross-check shares `_inst_index`, `W3P`/`W3S` and the record catalogue with the
production generator, so it falsifies prefilter, ordering and stratification bugs but *not* a bug in
the catalogue itself. `clean_layouts` is the one shared component independently validated (by the DP
count). A catalogue-level audit is separate work.

**Historical snapshot, superseded by §8.35.** The sentence recorded here was "`s=5` is still
running." Its fresh no-prefilter cross-check passed, and the exact closure/finalizer now licenses
the cell negative. The warning remains valid: an under-generating producer that sets
`complete=True` is the failure mode the filter architecture cannot catch on its own.


### 8.31.6 The mass-15 census is done, and the outer universe is 1,860  [V-2impl]

Pro computed it rather than specifying it. The `l = 3` outer universe is no longer "110 million
decompositions" or even "1,865 parity candidates" — it is **1,860 certified realizable circulation
orbits**, which is a finite target list the family ZDD can be built over directly.

| stage | count |
|---|---:|
| raw unordered simple-cycle multisets of mass 15 (17 partitions) | 110,126,456 |
| syndrome-zero raw tuples | 1,640,928 |
| distinct parity-admissible circulations | **1,328,208** |
| orbits under the **twisted symbol action** | 1,865 |
| orbits realizable by 27 distinct entered loops | **1,860** |
| non-realizable | 5 |

Orbit sizes `144 x 7`, `240 x 22`, `720 x 1836`. The five non-realizable orbits have sizes
`(144, 144, 240, 720, 240)` summing to 1,488, so labelled realizable circulations number
`1,328,208 - 1,488 = 1,326,720`. Exact labelled `(circulation, entered-loop-set)` pairs:
4,581,050,928 — which is why materialising all covers is the wrong architecture and the ZDD is
needed, but now over a 1,860-element outer list.

**Verified here, and it is two-implementation, not a replay.** Both bundle checksums and all 22
internal checksums match. Pro's census verifier reproduces `1,328,208 / 1,865 / rank 82` with the
exact size distribution; his realization checker reproduces `1,860 / 5` with exact zero-state counts
`{36: 834, 445: 26, 1722: 1570, 1778: 1609, 1838: 1829}`. Regenerating the full mass-15 census from
scratch takes 11 s and yields a **bit-identical** admissible file. Decisively, the same executable's
mass-10 calibration path returns **216,324 distinct and 14,400 admissible** — the numbers our own
independently written `src/verify_gamma_iso.py` produced — so the two codebases agree where we have
ground truth.

#### Defect: the orbit-representative file was not order-reproducible  [FIXED here]

`quotient_orbits()` popped representatives with `*S.begin()` on an `unordered_set` and wrote each as
found. The **set** of 1,865 canonical reps is deterministic; the **order** was not — two runs differ
in 1,864 of 1,865 positions. Every artifact keyed on `orbit_id` therefore pointed at a different
orbit after a rerun: the published non-realizable IDs `36, 445, 1722, 1778, 1838` land at
`699, 1863, 1694, 80, 57` in a fresh run, so reproducing the census and looking up "orbit 36" gives a
different, *realizable* orbit. `verify_mass15_census` misses it because it checks canonicality and
orbit partition, not order. `mass15_census_admissible.bin` was never affected — it is sorted and is
byte-identical across runs.

**Fixed in `pro/mass15/mass15_census_bundle_sorted/`.** `orbit_ordering.patch` buffers the canonical
reps and sorts them before writing, keyed on the 6-word little-endian packing — the comparison
`mass15_census_io.py` already uses to assert canonicality. `fix_orbit_ordering.py` applies the same
relabelling to the computed bundle without recomputing, remapping all six index-keyed artifacts and
recording the permutation. Verified:

- both of Pro's **unmodified** checkers pass — `1,328,208 / 1,865 / rank 82` with the exact size
  distribution, and `1,860 realized / 5 unrealized`;
- the five failed-state certificates survive with zero-state counts preserved exactly
  (`old 445 -> 0`, `1838 -> 8`, `1778 -> 44`, `36 -> 1768`, `1722 -> 1793`);
- the patched build's mass-10 output is sorted where the original's was not, over the identical set,
  `216,324 / 14,400` still exact;
- **an independent regeneration, canonically sorted, is byte-identical to the fixed file.**

An earlier draft of this section listed "canonical keys" computed with the wrong hex convention. The
encoding is `raw.hex()` of the record's 48 little-endian bytes (`mass15_census_io.py:79`). With the
ordering fixed, indices in the sorted bundle are stable and the keys are no longer load-bearing.

#### Unrealizability is concentrated on high-symmetry orbits

Four of the five non-realizable orbits are small — sizes 144 or 240 — out of only 29 small orbits in
the whole census, against one of the 1,836 orbits of full size 720:

```
small orbits (144/240):   4 of 29     = 13.8 %
full orbits (720):        1 of 1,836  =  0.054 %
                                       ~253x enrichment
```

That is not noise, and it is the kind of statement that generalises. A circulation with a large
stabiliser is dramatically likelier to admit no 27-loop realization. Worth putting to Pro: if
high-symmetry circulations are provably harder to realize, the same argument may price out
structure elsewhere in the frontier.

#### Scale correction

Our own spec (§8.31.4) predicted "~5.3 GB worst case, a routine C++ job" needing hash-sharding and
external sort. Actual: **11 seconds, ~475 MB**, no sharding, no external sort. The syndrome filter
collapses 110,126,456 to 1,640,928 *during generation*, so nothing large ever reaches disk. The M5
Max airdrop bundle was cancelled as unnecessary.

### 8.31.7 The `l = 3` entered-loop layer is materialized — no ZDD needed  [V-2impl]

Pro enumerated **every** 27-loop realization of the 1,860 realizable mass-15 circulation orbits.

| quantity | value |
|---|---:|
| realizable circulation orbits | 1,860 |
| complete normalized 27-loop realizations | **6,408,453** |
| per-orbit min / median / mean / max | 4 / 2,423 / 3,445.4 / 9,576 |
| packed database | 153,921,960 bytes (31 MB compressed) |
| independent verification | **6,408,453 / 6,408,453** |

**The consequence is architectural.** The entered-loop layer does not need a ZDD — it fits in a
direct memory-mappable database that all eight then-remaining `(1,3)` cells share (now four;
§8.35). Cover *discovery*
leaves the low-`s` pipeline entirely, and the frontier representation should begin one layer later:

```
stable mass-15 circulation orbit -> exact entered-loop realization (this database)
  -> choose t <= d with mass s -> selected incidence graph / anomalous kernel
  -> physical ports and chronology -> R0/R1 -> exact closure
```

The remaining `l = 3` difficulty is no longer "find or represent the 27-loop covers"; it is the
selected-incidence and port-compatible overlay on a known list of 6,408,453 normalized covers.

**Current-state addendum (§8.35).** “All eight remaining” above is historical. Exact closure has
removed `s=5..8`; together with the earlier `s=9` receipt, only `s=1..4` remain.

**Verified here.** Both release checksums match, all 20 internal checksums pass, and Pro's verifier
reproduces `{"orbits":1860,"covers":6408453,"verified":true}` on our hardware. It is a real check
rather than a replay: for every record it re-derives the full 120-coordinate multiplicity vector
`(1+d)` from the 27 marked-loop IDs, and separately checks distinctness, sortedness, uniqueness
within an orbit, and index/offset consistency — trusting neither the enumeration path, the earlier
cover counts, the earlier witnesses, nor the old unstable indices.

**The ordering defect is closed by mutual agreement, not just by a patch.** Pro independently
stabilized the census — sort canonical representatives before assigning IDs — and his
`mass15_census_orbit_reps_stable.bin` is **byte-identical** to the file our own
`fix_orbit_ordering.py` produced, with the entire 1,865-entry old-to-stable permutation matching
entry for entry. Both give the five unrealizable orbits stable IDs `0, 8, 44, 1768, 1793`. The old
IDs `36, 445, 1722, 1778, 1838` are historical metadata and must not be cited as persistent
identifiers.

**Scope.** This kills no cell. It removes the largest missing discovery step from the family
carrying ~88% of remaining estimated mass.

## 8.32 The nine-dimensional homology: verified, and correctly scoped  [V-2impl / narrowed]

`thm:gamma-homology` records the theorem, independently verified here with two Smith-normal-form
implementations. This section records what it is *worth*, after a Fable-max adjudication that
reproduced every number on both sides.

### 8.32.1 The 141-vs-131 census disagreement: nobody had a bug  [V]

Ours was `1/65/141/141/65`, Pro's `1/69/131/131/69`. Both are correct.

**The signature of an open path is gauge-dependent, and our basis-independence argument was wrong.**
A `GL_9(Z)` change of basis is indeed injective on the image — but that is not the only freedom.
The rows of `W` are cocycles chosen modulo `im(d1^T)`, and shifting a row by a **coboundary** is an
equally valid `W`. On a cycle that changes nothing; on an *open path with two endpoints* — which is
exactly what a gap is — it changes the signature by a function of the endpoints. Measured: random
coboundary shifts give censuses like `1/95/257/257/95`; different spanning-tree gauges give
`1/46/117/117/46`, `1/60/132/132/60`, `1/67/118/118/67`.

**The BFS tree rooted at the first vertex of the isomorphism's vertex order reproduces Pro exactly:
`1/69/131/131/69`**, with first row supports `16, 24, 30` matching his stated sparse basis. He had
told us the gauge — *"in one spanning-tree gauge"* — and his "relative homology signature ... two
ordinary boundary endpoints" is conceptually right: a path's canonical class lives in
`H_1(X, X^0) = Z^120/im(d2)` of rank 38, an extension of endpoint data `Z^29` by `H_1 = Z^9`. A
9-dimensional signature requires a **splitting** of that extension, and a spanning tree *is* a
splitting. He chose one; our nullspace-plus-greedy construction implicitly chose another.

The canonical, gauge-free census — distinct classes in `Z^120/im(d2)` — is **`1/120/360/360/120`**,
i.e. **injective** on interval gaps. The relative class of a clean gap carries exactly the gap set,
no more and no less; all apparent compression (65 or 69) is gauge noise.

> **Operational rule.** Fix one `W`, publish and hash it, use it everywhere. **Never compare
> distinct-signature counts of open paths between implementations** — compare only sums against the
> fixed `W`, or full relative classes. Note `lam(complement) = -lam(gap)` holds in *every* gauge, so
> the symmetry check that caught our earlier coordinate bug had no power to catch this one.

### 8.32.2 On the entered-loop side the integral layer adds nothing  [V]

The suspicion was right, and it is now measured:

- **`l = 2`:** of the 14,400 mass-10 circulations surviving the mod-2 parity filter, **zero** fail
  the integral condition.
- **`l = 3`:** all **1,865** admissible mass-15 orbit reps have `lam(d) = 0` — *including* the five
  unrealizable orbits (stable IDs 0, 8, 44, 1768, 1793). So it does not even explain the only
  unrealizability we know of.
- And it is automatic: materialized realizations are sums of loop columns, so `lam(d) = 0` forever.

The integral coordinates add nothing beyond the existing parity filter on either entered-loop
universe. `lam` is gauge-invariant on circulations, so this conclusion is canonical.

### 8.32.3 What actually survives, and the kill mechanism  [L]

**For a complete candidate the law is an identity.** `mu` is literally a sum of entered-loop columns
and all-ones is a fiber sum, so `d in im(d2)` automatically and `W g = -W t` holds for free. **The
invariant can never reject a completed object.** Its entire power is against *partial or relaxed*
descriptions — R0 port-level records, chain-capacity relaxations, separator joins.

`lam(t)` is **not** fixed by the cell: within a single realizable mass-15 orbit rep, the admissible
overlays `t <= d` of mass `s` already give 37 distinct `lam(t)` at rep 1, 133 at rep 2, 623–701 at
rep 100. So in general it is a per-candidate filter.

**But at exact capacity the inference inverts, and that is the mechanism.** For `(0,4)`, `Delta = 14`:
enumerating *all* length-22 budget-14 chains gives exactly **two** (matching §8.17.2's pair, same
`q`-word `0002002003003002002000`, same `z1<->z2` swap), and **both carry the same total gap
signature** `(0,0,0,0,2,-1,0,-2,0)`. The law then forces

```
lam(t) = (0,0,0,0,-2,1,0,2,0)      -- a single value
```

So the cell-level theorem shape is not "`lam(t)` is fixed by the cell" but

```
Lambda_max(gap side, at capacity)  disjoint from  -Lambda_achievable(t side)
```

with candidate quantification absorbed into two finite enumerations. Cost is low: exact-`M` lookahead
pruning made the `(0,4,14)` enumeration visit 1,061 nodes. Byproduct, bootstrapped soundly by
induction on budget and matching every recorded anchor: **`M(6..13) = 11, 13, 14, 15, 16, 17, 19, 19`**.
Skip the mod-2 reduction — it is strictly weaker (mod 2 collapses 141 to 92 at `q = 2`).

### 8.32.4 Certificate failure modes, ranked  [L]

1. **Completeness of the `t`-side achievable set** — a nonexistence claim quantified over candidates;
   a sampled or buggy overlay enumeration makes the kill unsound. Inherits exactly the R0-completeness
   worry of §8.31.5.
2. **Gap-side model leaks** — §8.19.3: the interval model is a theorem only at `e = 0`. Every open
   cell has `e >= 1, j >= 1`, so split and closed components hide omissions at lower defect and their
   gap vectors are **not** in the 720-state census. The certificate must include anomalous/split
   kernel signature sets or it is unsound. This is the §8.20.1 failure mode in new clothes.
3. **Gauge/coordinate mixing** — `t` and `g` must be evaluated under the same published `W` in the
   same arc order. Cheap hardening: carry the full 38-dimensional relative class (9 homology + 29
   flow rows) so boundary bookkeeping errors self-detect.
4. **Symmetry frames** — chain enumerations run from `Z0` under `S_6` reduction; the `t` side must be
   enumerated in the same frame or compared orbit-wise.

### 8.32.5 Verdict and budget  [decision]

Where it can bite, best first: **`(1,3) j=1 x=0`** — one anomalous slot, cells at exact equality
across their `Delta` range, and the `t`-side universe directly scannable from the materialized
6,408,453-realization database, which no other family has. Then `(2,2) j=1 x=1`. Weak at
`(2,2) j=2 x=0` (two anomalous slots, reachable sets union toward everything). Likely useless for all
three `(3,1)` families — `l = 1` leaves mass 5 on the `d` side and up to three anomalous components
give the pinning mechanism nothing to grab. Check each cell's `kappa`-vs-cap slack first: **one unit
of slack kills the mechanism outright.**

Also capping the human-theorem hope: any readable statement must be phrased in canonical terms
(realistically the ten `S_6` triangle classes), and the index-16 lattice means those do **not**
generate integrally — a human integer certificate needs the 2-adic refinement, which is harder than
the original note implies.

**Agreed plan, in order:**

1. **Adopt now, ~a day.** Fix one `W`, hash it, annotate records, add the 9-vector to separator join
   keys. Sound and cheap regardless of what follows.
2. **Nearly free, method-proving.** Finish a third kill of the already-dead `(0,4,14)` cell: the
   forced target `lam(t) = (0,0,0,0,-2,1,0,2,0)` is computed; enumerate the pinned chain's admissible
   overlays and check the target is missed.
3. **One measurement, not a project.** Instrument the 21,698-residual join with the 9-vector and
   measure the reduction. Pro's own order-of-magnitude criterion then decides mechanically.
4. **Only if 2 and 3 both hit** — build tie certificates for `(1,3) j=1 x=0`.

> **Do not delay the R0 providers or the exhaustive residual engine for any of this.** They are the
> critical path. The honest reading is that this invariant is a pruning coordinate *inside* that
> pipeline, not a substitute for it.

### 8.32.6 Verdict: the homology programme is closed by a telescoping identity  [V]

Task A — the method proof at the already-dead `(0,4)` `Delta = 14` cell — came back **target hit**.
The mechanism does not kill even the calibration cell, and the reason is stronger than a failed
enumeration: **the homology block is provably vacuous there.**

**The telescoping theorem** (machine-verified per chain, gauge-free). For the pinned configuration
the split overlay is not a free object:

```
t = sum(6 extra-loop columns) - 1_H          H = the 24-class hidden complement
g + 1_96 = sum(22 macro loop columns)        as literal vectors, verified coordinatewise
```

Every cocycle kills loop columns and `[1] = 0` by the fiber partition, so canonically in
`Z^120/im(d2)`:

```
[g] = -[1_96]        and        [t] = -[1_H] = [1_96]      automatically
```

So **every** family of full extra loops covering `H` satisfies the conservation law identically —
whether or not it exists as a cover. The law forces `lam(t) = lam(1_96)` and every admissible
candidate meets it for free. The genuine obstruction is §8.18's *"no loop has profile `(4,1)`"*, a
**nonnegativity / exact-cover** condition, invisible to any lattice invariant. The relaxed test
confirms it computationally: a free 6-multiset of support classes **hits** the homology-only target,
in both chains and both gauges.

**Why `e = 0` transfers nothing.** It is simultaneously where the interval model is a theorem and
where the invariant is toothless, from the same cause: at `e = 0` every component is a loop-column
object, and loop columns are exactly what `W` annihilates. Neither the success nor the failure of the
mechanism here says anything about a live cell.

**The one decisive test left.** The invariant can bite on the open cells only to the extent that
anomalous and split kernel incidence vectors are **not** loop-column sums. So the question reduces to
a single number per kernel — the **anomaly residue**

```
[kernel] - sum(involved loop columns)      in  Z^120/im(d2)
```

If that residue is zero across the `(j, beta, sigma)` catalogue, the programme is over by the same
telescoping. If it is nonzero, **those residues are the entire usable content of the invariant.**
Put to Pro in `SEND_TO_PRO_18.md`.

**A nontrivial conjunctive fragment, recorded but not claimed.** On the split-free sub-universe
(`t_H = 0`) the full 38-dimensional relative class **misses** the target — no 6-multiset of support
classes matches `[1_96]` — while the homology-only block hits and the boundary/flow-only block also
hits (witness `[5,16,30,47,51,118]`). Neither block alone excludes split-free configurations; the
joint class does. This rederives *"any real `(0,4,14)` candidate needs hidden-class splits"*
algebraically. It does **not** close the cell — depth-2 loops evade it, and §8.18's profile census is
what closes those — so it is not written up as a kill certificate.

**Status.** Per Pro's own fallback: keep the nine-vector as a cheap, sound join key; abandon the
theorem hunt unless the anomaly residues come back nonzero. `W` is now frozen and hashed
(`src/w_frozen.json`, `w_sha256 = 2d381a18cb0fc3b8b2f0383f6e142fc19b667683c0aaeea46fd81a26084a5aeb`),
in the spanning-tree gauge that reproduces Pro's census, with `src/verify_w_frozen.py` re-deriving
everything from the isomorphism JSON (12 checks, all pass) and a 3,600-entry macro catalogue at
`src/macro_lam_catalogue.json`. The capacity-uniqueness fact is **gauge-robust**: under the frozen
gauge `B = 4` has 84 achievable signatures rather than 98, still **exactly one** at the maximum.
Forced target under the frozen gauge: `lam(t) = (0,0,0,0,-2,2,0,3,-1)`.

## 8.33 The frontier moves: 38 -> 36, and the separator producer exists  [V-2impl]

### 8.33.1 The one-hole / maximal-split theorem  [V-2impl]

Pro, and the first frontier reduction in many rounds.

```
delta = e + l = 4,   Delta = 5l - s = 1,   beta = j - 1   ==>   no canonical path
```

**Verified here on every branch**, not only the two cells it empties. The counting:
`kappa = 24 - 4l + j`; `B - kappa = j - beta = 1`, so exactly one component carries an extra
weight-2 block; `a <= beta + 1 = j` anomalous components; cutting at anomalous occurrences and long
boundaries leaves at most `a + 2 + x` clean slots with `x = 4 - l - j`; the `kappa - a` clean
one-block trees hold at most `M(0) = M(1) = 4` per slot, giving

```
kappa - a <= 4(a + 2 + x)      ==>      5j <= 5a      ==>      a >= j
```

and with `a <= j`, **`a = j` with every inequality tight**. Equality then forces exactly `6 - l`
slots holding exactly `4(6 - l)` clean components — four per slot — so with total deficiency only 1,
at least one of the `j + 1 >= 2` anomalous occurrences is preceded by **four consecutive full
components**. Our own TC2 (`src/verify_f2_proof.py`) then closes it: the share profile after a
four-full run is exactly `(3,3,5,5,5,5)` over all 720 states, so the next component needs
`Delta_H >= 3` — against `Delta = 1`.

Both computational inputs were **already `V`-tier here before Pro used them**, which is the strongest
position a proof of ours can occupy. Recorded as `cellclass:d4-onehole-maxsplit`, checker
`src/verify_onehole_maxsplit.py`.

**The two whole-cell kills required both sides.** `(3,1) s=4 j=1 x=2` and `(2,2) s=9 j=1 x=1` have
`j = 1`; Pro's theorem kills `beta = j - 1 = 0`, and our F2 branch bound — `beta <= j - 1` at
`Delta = 1`, sent in round 16 — had already killed `beta = 1 = j`. Neither empties those cells alone.
It also kills the maximal-`beta` branch of `(3,1) s=4 j=2`, `(3,1) s=4 j=3` and `(2,2) s=9 j=2`, and
re-proves `(1,3) s=14`.

**Frontier: 209 cells, 173 dead, 36 open.**

### 8.33.2 The arithmetic reaches `Delta = 2` and `3`; the rigidity does not  [V]

Computed here while verifying. Clean slots hold `<= M(def)` each with total clean deficiency
`<= Delta`, so extra capacity over the all-full baseline is `M(Delta) - M(0)`:

```
Delta = 1:  extra 0     (M(1) = M(0) = 4)      5j <= 5a        -> a >= j
Delta = 2:  extra 3     (M(2) = 7)             5j <= 5a + 2    -> a >= j   by integrality
Delta = 3:  extra 3     (M(3) = M(2) = 7)      5j <= 5a + 2    -> a >= j   by integrality
```

So **`a = j` is still forced at `Delta = 2, 3`** on every `(l,j)` branch. What is lost is the
*rigidity*: at `Delta = 1` every inequality was tight, and that tightness is what delivered the
four-full-run predecessor. At `Delta = 2, 3` there is slack 2.

Two handles, put to Pro in `SEND_TO_PRO_19.md`. The slack arises **only** from a single
deficiency-2 clean slot — two deficiency-1 slots buy nothing, since `M(1) = M(0)` — so the analysis
splits into "all slots full" (Pro's argument verbatim) and "one exceptional slot carrying both units".
And `M(3) = M(2)` means `Delta = 3` inherits `Delta = 2`'s slack without adding any, so `Delta = 3`
may come free if `Delta = 2` closes. Target if it works: `(3,1) s=3, s=2` and `(2,2) s=8, s=7`.

### 8.33.3 The separator segment producer  [V-2impl, infrastructure]

Pro shipped the v3 theorem, record format, connector signatures, join predicates and a reference
checker — explicitly *not* a generator. That producer now exists, and his `join_frontiers` consumes
it unmodified.

`pro/r0r1/.../separator_segment_producer.py` takes a cell plus a `SeparatorOuterBranch` fixing the
global kernel, colour shapes, every occurrence's physical start **and exit**, the colour word and the
separator positions and weights; it emits sorted deterministic per-segment frontiers, refusing
unsupported families up front with `complete=False`.

**Validated in both directions of the factorisation theorem on concrete data.** A synthetic battery
of 16 branches over 47,476 routes compared the reference join against a **sequential chronological
DFS that never factorises**, with matching route multisets on every branch — and the battery refuses
to pass if total routes is zero. Then 12 real-cell branches across all three gated families: every
frontier (85–14,287 records) matched an independent no-prefilter re-enumeration **exactly as a
multiset**, layout counts agreeing three ways, largest check 3,121,920 raw trials -> 5,518 accepted.
Ten joins empty, two nonzero (144 and 576 residuals) — so the machinery surfaces nonzero joins rather
than rubber-stamping zeroes. Cost 0.12–46 s per branch.

**It is not yet cell evidence.** All real-cell runs used clearly-labeled DEMO kernels and ports;
every receipt carries `cell_zero_claim = false`. A cell zero needs a **complete outer-branch
enumerator** — kernels x ports/exits x colour words x separator positions and weights, with a
completeness argument — and that does not exist. It is the same per-family work the R0 providers
need.

**One flagged soundness gap, and its direction is favourable.** Predicate 5's clean-vs-kernel
disjointness is enforced by neither the producer nor `join_frontiers`. For *killing* cells this is
harmless — the join over-approximates, so an empty join still soundly implies no legal route. It
matters only for nonempty joins, where the consumer must filter before claiming a witness.

Gates 15 cells after the one-hole kills: `(2,2) j=1 x=1` 8, `(3,1) j=2 x=1` 4, `(3,1) j=1 x=2` 3.
At `x = 2` a cell zero requires **both** compositions `[1,1]`/`[4,4]` and `[2]`/`[5]`.

### 8.33.4 Capacity sweep of the separator-gated cells  [V-2impl]

Same counting move as §8.33.1, swept across all 15 separator-gated cells x every admissible `beta` x
every composition. **No whole cell dies by counting alone** — but 17 branch/shape rows do, and one
entire composition dies family-wide. The counting layer is now exhausted on these cells.

| family | what dies | M provenance |
|---|---|---|
| `(2,2) j=1 x=1` | `beta=1` dead at `s=3..8` (`N=19..23` vs cap `15..21`); survives at `s=2` only, at **exact equality 24=24** | `s=5..8` verified; `s=3,4` census |
| `(3,1) j=2 x=1` | `s=3 beta=2` dead (both `q`); `q=1` shape dead at `beta=1`, `s=2,3` | verified |
| `(3,1) j=1 x=2` | **composition `[2]` dead at every `s` for every `beta`** — the weight-5 route eliminated family-wide; `[1,1] beta=1` dead at `s=2,3` | verified |

Net: `(3,1) j=1 x=2` reduces to **`beta=0`, composition `[1,1]` only** — and since a cell zero at
`x = 2` requires *both* compositions, the `[2]` half of that obligation is now discharged by counting
for the whole family. Six of the eight `(2,2) j=1 x=1` cells reduce to `beta=0` only. Every kill was
corroborated by an exact-totals template DP giving zero layouts for every `d_A in 0..Delta`
(corroboration only; the verdicts rest on the `M` bound).

**Sub-slot derivation** (the soundness-critical piece). Every block is either an anomalous occurrence
or a one-block clean component. There are exactly `m_occ = (j - beta) + q` occurrences, from the
schema equality `sum_H (t_H - 1) = j - beta`; the sweep ranges over **every** `q = 1..j` rather than
fixing `q = j`, so the SEND_TO_SOLC_1 failure mode cannot recur. Clean components form maximal
weight-3 runs, ending only at route start/end, an adjacent occurrence, or a long boundary; each long
boundary is a **single junction** between two consecutive blocks, so it splits at most one run once.
Hence runs `<= m_occ + m_sep + 1`, with `m_sep` the number of composition **parts**. The naive
`2j - beta + 1 + x` is this bound at `q = j` with all parts of size 1 — the earlier 4-vs-5
discrepancy on `[2]` is exactly the part-of-size-2 case, a derived count and not a slot merge.

Error directions, all conservative: run count is an attained maximum (over-counting inflates capacity,
which is safe); `M(b)` is a true upper bound; the budget DP maximizes exactly at `d_A = 0`, the most
generous split, and `M` non-decreasing makes that dominate all `d_A`; `N_clean = kappa - q` is frozen
manifest accounting; and a kill is required for **all** `q`, with `q = j` always the hardest case.

#### `M(6..9)` is now three-implementation verified

```
M(6) = 11    M(7) = 13    M(8) = 14    M(9) = 15
```

Bootstrapped by induction on budget, then **independently confirmed twice**: an exhaustive census of
all normalized chains at budget `<= 9` (199,245 nodes, no length pruning at all, adjacency re-derived
from the metric and shown equal to `base.ADJ`, max-chain counts `4/2/2/20` reproducing `six_clean`'s
`EXPECTED_CHAIN_COUNTS`), and our own `port_macros.enumerate_chains`. Pro's confirmation is still
outstanding but no longer load-bearing.

#### The survivors are the next targets

Two branches sit at **exact equality**, which is precisely the configuration Pro's one-hole theorem
exploits — his argument is an equality-forcing argument:

```
(2,2) s=2 j=1 x=1   beta=1        24 = 24
(3,1) s=4 j=2 x=1   beta=0, q=1   20 = 20
```

Margin-1 survivors, the next rung: `(2,2) s=7 j=1` `beta=0` (18 vs 19); `(3,1) s=2 j=2` `beta=0 q=1`
and `beta=1 q=2` (22 vs 23); `(3,1) s=2 j=1 x=2` `beta=0 [1,1]` (22 vs 23). None of these were
stretched into kills.

#### A correction to our own reasoning

In tasking the sweep we wrote that "every `Delta = 1` branch of these families is already dead". That
is true only at `j = 1`. F2 gives `beta <= j - 1` and the one-hole theorem kills `beta = j - 1`, so
the two compose to an empty cell **only when `j = 1`**; at `j = 2, 3` they leave `beta = 0` (and
`beta = 1` at `j = 3`) alive. `src/verify_onehole_maxsplit.py` prints exactly this and we contradicted
it in prose. The sweep ignored the instruction and found `(3,1) s=4 j=2` `beta=0` **alive at exact
capacity** — one of the two best remaining targets.

### 8.33.5 `Delta in {2,3}` extends the diagonal: 36 -> 32  [V-2impl, two gaps]

Pro recovered the rigidity we had identified as missing.

```
delta = 4,   Delta in {2,3},   beta in {j-1, j}   ==>   no canonical path
```

At `j = 1` the only cycle ranks are `beta = 0, 1 = j-1, j`, so four cells empty: `(3,1) s=3 j=1 x=2`
and `(2,2) s=8 j=1 x=1` at `Delta = 2`, `(3,1) s=2 j=1 x=2` and `(2,2) s=7 j=1 x=1` at `Delta = 3`.
It also removes every admissible `beta = j-1` and `beta = j` branch on those diagonals at `j = 2, 3`.

**Verified here** (`src/verify_twothree_hole.py`): the `beta = j` branch reduces to `1 + D + 5j <= 5a`
against `a <= j`; the `beta = j-1` branch to `5j <= 5a + (4-D)`, forcing `a = j` by integrality, with
`r = 6-l` forced because `r <= 5-l` caps capacity at `23-4l` against a required `23-4l+D`. The new
ingredient is an **endpoint-safe chain table**

```
M(0..3) = (4, 4, 7, 7)          S(0..3) = (3, 4, 7, 7)
```

which our own enumerator reproduces exactly. `S(0) = 3` against `M(0) = 4` is load-bearing: that one
unit of lost capacity per endpoint-safe slot *is* the rigidity. With `p = j+2` endpoint-safe slots and
`r = 6-l`, capacity `4r-p+4 < 4r+1` at `D=2` and `4r-p+5 < 4r+2` at `D=3` for every `j >= 2`; `j = 1`
lands on **exact equality**, which is why it needs the finite four-port enumeration. Our own capacity
sweep independently found those same `j=1` rows at equality.

**Two pieces not replicated here**, and the whole `j=1` case rests on them: the **mirror four-full
lemma** (six *outgoing* boundary loops before a four-full run also sharing `(3,3,5,5,5,5)`) and the
**four-port enumeration** (2,160 port configs / 9,736 partial pairs at `Delta=2`; 4,320 / 33,312 at
`Delta=3`; zero residuals both). Pro's standalone checker would close both; we have its SHA-256 but
not the file. Until then these four cells are recorded but not archive-grade.

**Composed with our sweep again.** §8.33.4 had already killed `beta=1` at `(2,2) s=7,8` and the
`[1,1] beta=1` and `[2]` branches at `(3,1) s=2,3`; Pro's theorem kills `beta=0` on the same cells.
Neither empties them alone — the same pattern as §8.33.1.

#### How far the diagonal goes: `Delta = 5` is tighter than `Delta = 4`

Extending our tables to budget 5:

```
M(0..5) = (4, 4, 7, 7, 10, 10)
S(0..5) = (3, 4, 7, 7, 10, 10)
```

**`S = M` for every `d >= 2`** — the endpoint-safe penalty bites only at `d = 0`. That is the
structural reason the mechanism weakens with `Delta`: deficiency can be parked in the endpoint-safe
slot at no cost. Both branch computations survive to `D = 5` untouched (`beta = j` dead at
`D = 2,3,4,5`; `beta = j-1` forcing `a = j` throughout). The endpoint-safe kill, with
`req = 4r-1+D` against capacity `4r-(j+2)+gain`:

```
D = 4   l=1: j=1  24 vs 23  ALIVE (slack 1)   j=2  23 = 23  equality   j=3  DEAD
        l=2: j=1  20 vs 19  ALIVE (slack 1)   j=2  19 = 19  equality
D = 5   l=1: j=1  24 = 24   EQUALITY          j=2  DEAD               j=3  DEAD
        l=2: j=1  20 = 20   EQUALITY          j=2  DEAD
```

So `Delta = 5` lands on the same exact-equality configuration the four-port enumeration already
closed at `Delta = 2,3`, while `Delta = 4` leaves `j=1` a full unit of slack. Cause: `M(5) = M(4)`,
so `extra` is flat while the requirement grows — the same flat step `M(3) = M(2)` that let
`Delta = 3` come free after `Delta = 2`.

Live targets: `Delta = 4` is `(3,1) s=1` and `(2,2) s=6`; `Delta = 5` is `(2,2) s=5`. Put to Pro in
`SEND_TO_PRO_20.md`, with the general question: the slack is `1 + (M(D) - M(0)) - D`, equal to
`2, 1, 3, 2` at `D = 2..5`, and grows wherever `M` has a flat step — so the mechanism looks like a
finite sequence of diagonals rather than a general method, and the `(1,3)` column at `Delta = 7..14`
is likely out of its reach entirely.

### 8.33.6 `Delta = 5, j = 1` falls to kernel enumeration, and the diagonal ends  [L]

Pro. **32 -> 31.** `(2,2) s=5 Delta=5 j=1 x=1` is canonical-UNSAT in both `beta` branches.

This one is **not** a capacity theorem — the diagonal mechanism does not reach `Delta = 5`. It needed
mandatory incidence support restored and the one-hole anomalous kernel enumerated exactly.

**Verified here, capacity steps only.** `kappa = 21 + beta`.

```
beta=1:  B-kappa=0; remove the cyclic component, cut at the single weight-4 boundary
         -> <=3 clean slots, F_3(5) = 18 < 21 required            DEAD by counting
beta=0:  kappa=21, one component in two blocks, 20 others
         <=3 slots would give F_3(5) = 18 < 20   -> exactly 4 clean slots forced
         Delta_A >= 2 leaves clean deficiency <=3, F_4(3) = 19 < 20  -> Delta_A in {0,1}
```

All four numbers reproduce. **Not replicated here** are the two finite enumerations that finish it:
`Delta_A = 0` giving 237,600 port/layout configs -> 1,792 support-free residuals -> **0** once `A`'s
mandatory boundary-loop incidences are applied (every residual already used one as a clean loop); and
`Delta_A = 1` giving 984 R1 residuals -> 918 exact-kernel constraints -> 336 one-hole trees -> 18
two-path covers with both starts -> **0** four-port completions. Tiered `L` until his standalone
checker runs here.

#### He corrected our arithmetic, in the unsound direction

We reported `Delta = 5, j = 1` at exact capacity equality. **Wrong.** We maximised by concentrating
the whole deficiency budget in *one* clean slot; the true maximum is a **partition** maximum, and
spreading does better:

```
(1, 2, 2 ; 0)   ->   S(1) + S(2) + S(2) + M(0)  =  4 + 7 + 7 + 4  =  22      vs 20 required
single slot     ->   S(5) + S(0) + S(0) + M(0)  = 10 + 3 + 3 + 4  =  20
```

Under-estimating capacity is the direction that makes a **live** branch look dead. We used it only to
pick targets, never to claim a kill, but the exact slacks are `+2` at `(D=4,j=1)` and `(D=5,j=1)`,
`+1` at `(D=4,j=2)` and `(D=5,j=2)` — all reproduced. `src/verify_twothree_hole.py` now computes a
genuine partition maximum; **the `Delta = 2,3` verdicts are unaffected**, since the two formulas
coincide there, and the checker still passes.

#### Strategic verdict: the counting layer is exhausted

> **The general diagonal capacity theorem ends at `Delta = 3`. Beyond it the right continuation is the
> R1/R2 finite-kernel pipeline, not more coarse capacity algebra.**

That is Pro's answer to the question posed in `SEND_TO_PRO_20.md`, and it closes the diagonal hunt.
The `Delta = 4` cells and `(2,2) s=5 j=2` each need their own support/kernel enumeration — which is
precisely the R0-provider and separator work already in flight. **No further diagonal sweeps.**

### 8.33.7 `Delta = 4, j = 1` falls, and the `(3,1) j=1 x=2` family is gone  [L]

Pro. **31 -> 29.** `(3,1) s=1 x=2` and `(2,2) s=6 x=1` are both canonical-UNSAT in both `beta`
branches. The `(3,1) j=1 x=2` family is now **completely empty**; `(2,2) j=1 x=1` drops to four cells.

**Verified here — all eleven capacity claims**, with `M = (4,4,7,7,10,10)` and `S = (3,4,7,7,10,10)`.
`kappa = 24+beta` at `(3,1) s=1`, `20+beta` at `(2,2) s=6`.

```
beta=1   B-kappa=0, every component one block; remove the cyclic one, cut at the long boundaries
         (3,1) x=2:  <=4 clean chains,  F_4(4) = 22 < 24        DEAD
         (2,2) x=1:  <=3 clean chains,  F_3(4) = 18 < 20        DEAD

beta=0   (3,1): 4 slots give F_4(4) = 22 < 23 clean  ->  5 slots forced
         (2,2): 3 slots give F_3(4) = 18 < 19 clean  ->  4 slots forced
         Delta_A >= 3 leaves clean deficiency <= 1:
             F_5(1) = 20 < 23   and   F_4(1) = 16 < 19          ->  Delta_A in {0,1,2}
         endpoint-safe capacity, p = j+2 = 3 safe slots:
             l=1: Delta_A=1 -> 22, Delta_A=2 -> 21   vs 23 required   both DEAD
             l=2: Delta_A=1 -> 18, Delta_A=2 -> 17   vs 19 required   both DEAD
```

So only a **full** repeated component survives to enumeration in each cell.

**Not replicated here** are the two finite searches that finish it. At `s = 1` every transition is
proper even in the unrestricted metric model — an improper one needs three selected generators in one
rotation class, i.e. local surplus `>= 2`, impossible at `s = 1` — giving 139 normalized repeated
kernels x 6 separator distributions -> 55,878 kernel/layout pairs -> 41,978 middle candidates -> 312
left-compatible pairs -> **0**. At `s = 6`, 103,680 port/layout configs -> 1,504 support-free
residuals -> **0** once the full component's two boundary-loop vertices demand all five of their class
incidences (11,552 class conflicts, 932 loop conflicts). Tiered `L` until his four-hole checker runs
here.

#### His one-hole checker now runs here, and matches byte for byte

The `Delta = 1` artifacts arrived. All three SHA-256s match, and executing
`pro/theorems/one_hole_maxsplit_obstruction.py` reproduces his frozen expected output **exactly** —
including its own conclusion string and the two cells it names. `cellclass:d4-onehole-maxsplit` is
therefore two-implementation from genuinely independent codebases, not merely from our own verifier.
The four-hole and two-/three-hole releases were not in that drop and are still needed to lift
`cellclass:d4-twothree-hole`, `cellclass:d4-fivehole-j1` and `cellclass:d4-fourhole-j1` off `L`.

#### The pattern in what is left

All seven of Pro's kills are at `j = 1`, and he explicitly declines to claim the adjacent `j = 2`
cells. Every remaining cell has `j >= 1`. So the open question his method raises is whether the
repeated-component argument extends to **two anomalous colours** — that is what stands between the
then-current 29 (now 24; §8.35) and the `(2,2) j=2 x=0` and `(3,1) j=2 x=1` families,
13 cells between them.

## 8.34 The `L`-tier audit: the result reduces to two named lemmas  [V / L]

An independent audit of all fourteen `L`-tier items under `rung:872`. Ledger after it: 82 rows,
0 problems, **33 checkers, 0 failures** (three added). No claim was weakened; one dependency-graph
omission was found and repaired.

### 8.34.1 Four items are provable and now replayable  [V]

**`lemma:pro-L1` is a complete proof, and its one unstated step closes.** The recorded chain proves
trim, `wt(pi_i, pi_{i+1}) <= t_{i+1} - t_i`, `|R| = n + sum wt <= |S|`, and termwise equality at
minimality. The apparent gap — "hence every internal bridge permutation occurred earlier" — closes in
two moves: at termwise equality the bridge of `R` is the last `wt` characters of `pi_{i+1}`, which are
literally the characters `S` appended, so **`R` equals the trimmed `S` character for character**
(machine-checked on every witness); the old-window property is then *definitional*, since a new
permutation window strictly inside a consecutive-first-occurrence gap would itself be a first
occurrence splitting that gap. So L1 needs no fixed-point iteration and no normal-form uniqueness:
**every** shortest superpermutation, trimmed, already has the property. Checker
`src/verify_first_occurrence.py` — coverage, the inequality at every pair, reconstruction,
`R == trimmed S`, zero premature windows, idempotence — passing on the `n=4` 33, both `n=5` 153s,
Houston's 872 and our 873.

**`scope:canonical-suffices` is sound as recorded.** Induction on length: given `a(6) >= L`, any
covering string of length `L` is shortest, hence canonical after trimming by L1 (which applies
*because* it is shortest); its canonical parse lands in some cell of the delta level by confinement
plus enumeration (`V-2impl`, metric, so it applies to any parse); all cells at that level dead for
canonical objects gives the contradiction. The "not cell-preserving" caveat on L1 is irrelevant here
because the argument only ever uses the **union over a level** — and the ledger enforces exactly that
mechanically, via `scope_of` propagation, `dead_for` tags on all twelve L1-descendant cell classes,
and the `TOTAL_CELLS` closure count in `validate`.

**`thm:s1-proper` is stronger than recorded — fully verifiable and metric as claimed.** Every
non-logical step is now machine-checked in `src/verify_ltier_identities.py`: a full 720x720 scan
showing the weight-2 successor set is exactly `{tau2(u), shift^2(u)}`; `u, shift(u), shift^2(u)`
pairwise distinct, in one rotation class, on **three distinct marked loops**; and the flag bijection.
No canonicalization enters anywhere, so the `all-objects` tag on `cellclass:d3-s1-dead` is safe.

**`lemma:H2-prime` and `lemma:pro-L2` are line-audited and correct**, modulo their true dependencies
(below). The earliest-skip argument was walked end to end, with `genLoop(tau2 x) = genLoop(shift x)`
and the flag-generator uniqueness both machine-checked 720/720. "Earliest" is a WLOG in the canonical
setting; the metric exceptions escape precisely because their earliest skip is forward — over a *new*
generator, which L1 forbids.

### 8.34.2 The finding: a missing dependency edge  [repaired]

**`H2-prime`'s written proof proves *skip-freeness*; its stated conclusion is "H is an interval
macro". The step between them is exactly `lemma:pro-L3`** (via L2's corollary). The row's deps listed
only `pro-L1` — so `lemma:anomaly-ledger`, and through it the 35 priced cells and `rung:871`,
consumed L3's content with **no edge in the graph**. Had L3 ever been narrowed, the ledger would not
have propagated it. `pro-L2` and `pro-L3` are now deps of `H2-prime`. Effective tiers are unchanged
(everything was already `L`), but the graph is honest again, which is the ledger's entire purpose.

### 8.34.3 What is irreducible: exactly two lemmas  [L]

**`lemma:pro-L3`** is the one that cannot be verified here. Its recorded proof is a single line —
"established from bijectivity of `sigma` on the component's selected incidences, with no leaf-by-leaf
case analysis" — and the actual argument is not in this archive. Its content: *a one-block skip-free
component has exactly one deficient loop, that loop's selected generators form a single cyclic
h-interval, and the transfer is exactly `P^q`, at arbitrary local surplus*. Its scope is sharp: false
metrically (explicit counterexample, exit `245163` against `P^8 = 145623`), true canonically. Evidence
is the strongest of anything in the campaign — complete-data zero failures at `n=5` (1,362 metric plus
1,346 canonical at `delta=2`; 43,026 at `delta=3`) and 31,256 terminal blocks at `n=6`.

**`lemma:anomaly-ledger` decomposes** into H2' (audited) + the packet/reset bookkeeping
(`lemma:pro-reset`, whose finite steps are `V-orch` via `verify_reset_proof.py`) + the `F_r`
arithmetic over `table:M` (`V-2impl`). So its irreducible `L`-content is **exactly `pro-L3` and
`pro-reset`'s general inequality** — nothing else.

**`schema:obligation-hierarchy`** is sound as a schema: every level prunes only with proofs
(fail-closed), so a zero is conclusive *given producer completeness*, which the ledger tracks
separately and honestly. One scope note, checked: `cellclass:d4-fivehole-j1` is an `s=5` cell, and our
`s=6..9` completeness result does not cover it — but it does not need to, because that cell's producer
is Pro's own enumeration, not our R0 provider, which covers only `(1,3) j=1 x=0` and never touches
`(2,2)`. Its `beta=1` branch needs no producer at all.

### 8.34.4 The publication shape

Write up as proved, all replayable: **`pro-L1`** (with the closing argument above),
**`scope:canonical-suffices`**, **`thm:s1-proper`**, and **`H2-prime`/`pro-L2`** as one combined
writeup conditional only on L3.

Keep as the result's **two standing hypotheses**, unless Pro supplies written arguments:
**`lemma:pro-L3`** and **`lemma:pro-reset`'s general phase-packet inequality**. Every other item among
the fourteen reduces to these two plus `V`-tier tables. The honest publication sentence:

> `a(6) = 872` modulo two named structural lemmas, each stated exactly, each with complete-data
> verification at `n = 5` and no known `n = 6` counterexample.

If Pro's sigma-bijectivity argument arrives, only `pro-reset` remains.

### 8.34.5 `Delta = 6, j = 1` falls; and the `j = 2` tail is isolated  [L]

Pro's eighth cell. **29 -> 28.** `(2,2) s=4 Delta=6 j=1 x=1` is canonical-UNSAT in both `beta`
branches. `(2,2) j=1 x=1` drops to three cells.

**Verified here, every capacity claim.** `kappa = 22 + beta`.

```
beta=1   B-kappa=0; remove the cyclic component, cut at the single weight-4 boundary
         -> <=3 clean chains, F_3(6) = 21 < 22 = kappa-1                      DEAD
beta=0   kappa=22, 21 clean components
         Delta_A >= 3 leaves clean deficiency <=3, F_4(3) = 19 < 21   -> Delta_A in {0,1,2}
         three-slot geometry needs F_3(5) = F_3(4) = 18 < 21          -> forces Delta_A = 0
```

We independently confirmed the exact-capacity case split: the **only** type triples holding 21
components on three slots at budget 6 are `(2,7),(2,7),(2,7)` and a permutation of
`(4,10),(2,7),(0,4)` — exactly the two he enumerates.

**Not replicated here: four finite searches.** Three-slot geometry in both placements — 20,160 port
configurations -> 0, and 181,440 -> 3,421,440 disjoint partial pairs -> 0. The second placement is
worth naming: it is the case where a base region is **empty** and the long edge splits one of the
others, which *"a naive three-nonempty-regions enumeration would silently miss"*. Four-slot geometry:
`Delta_A = 0` gives 708,480 configurations -> 2,040 support-free residuals -> **0** under mandatory
boundary-loop obligations alone; `Delta_A = 1, 2` give **0 at R1** under a transfer-free relaxation
(`omega <= 1`, `omega <= 2`), conclusive precisely because relaxed.

#### The `j = 2` tail is now isolated to the genuinely new case

Recorded as `gap:j2-onecolour-dead`. In the nearest `j = 2` cell, `(3,1) s=1 Delta=4 j=2 x=1`: if the
two extra block occurrences belong to **one** component in three blocks, capacity plus the four-full
wall force that component full; at `s = 1` the complete three-block catalogue is 1,092 normalized
kernels, and the exhaustive relaxed calculation gives 104,832 kernel/layout pairs -> 8,952 nonempty
port systems -> 3,818 accepted region extensions -> **0**.

> **Any survivor in that cell must use two distinct two-block colours.**

So the large search tail there is not hidden one-colour complexity — it is specifically the
two-open-colour `H/K` interleaving problem.

#### Strategic, in his words

> *The next structural step is no longer "extend the one-component argument." That extension is
> exhausted. It is: **two jointly open anomalous colours with shared incidence context**.*

That is his second strategic verdict of the campaign, and like the first (the diagonal ending at
`Delta = 3`) it is actionable: eight cells fell to one-component arguments, and the then-remaining
28 (now 24; §8.35) are either `(1,3)` (8 cells at that checkpoint) or `j >= 2` (13 cells in
`(2,2) j=2 x=0` and
`(3,1) j=2 x=1`, now known to require genuine two-colour interleaving), plus `(2,2) j=1 x=1` at
`s = 1,2,3` and `(3,1) j=3 x=0`.

## 8.35 Four exact `(1,3)` cells close: 28 -> 24  [V-orch computation; L reduction]

This section supersedes the present-tense sweep snapshots in §§8.31.5 and 8.31.7. Sol-B executed
the prescribed measured-residual order

```text
s=7 (3,480) -> s=6 (5,102) -> s=5 (6,486) -> s=8 (6,630).
```

All four cells are exact canonical UNSAT:

| `s` | `Delta` | exact provider partition | exact kernels | metric covers | fixed starts | four-port completions | final receipt SHA-256 |
|---:|---:|---|---:|---:|---:|---:|---|
| 7 | 8 | `7,288 = 3,808 + 3,480` | 34,894 | 271,548 | 1,178 | **0** | `db64fc95903e4db113715df909aec20f53cd9c874f909648675ad5591f0ead75` |
| 6 | 9 | `8,590 = 3,488 + 5,102` | 4,100 | 59,560 | 488 | **0** | `49b7614a69667280e83de838f79ed8d2f6b5454badbbb32b16ecfd9293242cc7` |
| 5 | 10 | `13,094 = 6,608 + 6,486` | 2,586 | 15,374 | 376 | **0** | `1d2964b4b8e5e142047cb2ce57e2f8f18333b0f76685fe93b5d737f002cce3a6` |
| 8 | 7 | `9,910 = 3,280 + 6,630` | 84,930 | 1,920,610 | 3,796 | **0** | `61b2d6400737b9992589b8164653a1545130a1d289e920d361c57586bccf9b3a` |
| **total** |  | `38,882 = 17,184 + 21,698` | **126,510** | **2,267,092** | **5,838** | **0** | four content-addressed negatives |

The final receipt paths are

```text
runs/solb_5/l3_residual/final/e1_l3_s5_j1/final_receipt_1d2964b4b8e5e142047cb2ce57e2f8f18333b0f76685fe93b5d737f002cce3a6.json
runs/solb_5/l3_residual/final/e1_l3_s6_j1/final_receipt_49b7614a69667280e83de838f79ed8d2f6b5454badbbb32b16ecfd9293242cc7.json
runs/solb_5/l3_residual/final/e1_l3_s7_j1/final_receipt_db64fc95903e4db113715df909aec20f53cd9c874f909648675ad5591f0ead75.json
runs/solb_5/l3_residual/final/e1_l3_s8_j1/final_receipt_61b2d6400737b9992589b8164653a1545130a1d289e920d361c57586bccf9b3a.json
```

Each filename digest is the file's SHA-256. Each receipt has
`COMPLETE_EXACT_NEGATIVE`, `UNSAT`, `negative_claim_allowed=true`, a terminal uncapped owner run,
row-for-row agreement with the separately written verifier, a live independent replay and live
provider regeneration from the frozen source inventory. The fresh crosschecks independently
enumerated every legal triple without the production prefilter and reproduced the accepted stream
exactly in every expected stratum. The physical provider stream is the disjoint union of the
conflict and residual streams, with no gap or duplicate. Since no residual has a four-port
completion, R3 is vacuous.

The `s=5` and `s=8` receipts use final-schema v2. This changes no mathematical check: the v1
provider-materialization timeout of 900 seconds was too short for the measured `s=5` replay, so v2
raises only that subprocess limit to 3,600 seconds and changes the schema tag. A mechanical delta
test proves the remainder of the finalizer is byte-for-byte v1.

### 8.35.1 Scope and tier

The scope is **canonical-cell UNSAT**, not arbitrary metric paths. The owner receipts' own tier is
`V-orch`; the ledger's effective tier is `L` because these cells compose with `pro-L1`, `pro-L3`
and the canonical structural reduction. The results therefore remove four cells without changing
the already-established bound

\[
871 \le a(6) \le 872.
\]

### 8.35.2 Synchronized frontier

Pro's concurrent `cellclass:d4-sixhole-j1` result first moved the live frontier `29 -> 28`.
These four receipts then move it

```text
209 cells: 181 dead, 28 open
          -> 185 dead, 24 open.
```

The 21,698-row `(1,3)` residual queue is exhausted. Five `(1,3)` cells are now closed in total,
`s=5..9`; the exact remaining family partition is

```text
(1,3) j=1 x=0       4
(2,2) j=2 x=0       9
(2,2) j=1 x=1       3
(3,1) j=3 x=0       4
(3,1) j=2 x=1       4
                     --
                     24
```

The equivalent marginals are

```text
j: {1: 7, 2: 13, 3: 4}
x: {0: 17, 1: 7, 2: 0}
l: {1: 8, 2: 12, 3: 4}
Delta: {1:3, 2:3, 3:3, 4:3, 5:1, 6:1, 7:2, 8:2, 9:2,
        10:0, 11:1, 12:1, 13:1, 14:1}
```

### 8.35.3 Generic closure and sharding: exact capability, narrow claim

Round 6 also delivers `solb6_generic_closure.py` and `solb6_sharding.py`. The exact backend
supports self-describing `n=6`, `delta=4`, support-free `x=0` residuals with arbitrary `q<=j`
anomalous colours, `t_H in {1,2,3,4}`, per-colour kernels, global loop and disjointness checks,
metric covers, chronology including empty slots, deterministic caches and half-open range shards.
It refuses `x>0`, nonzero known-support masks and every unsupported or incomplete handoff with
`complete=false`, `verdict=UNKNOWN`.

The trust boundary is load-bearing: callback-neutral shards and merges are transport-only, and
even the generic source-pinned semantic replay closes only the **exact bound stream**. It never
claims canonical-cell UNSAT, because a caller could have supplied a strict subset. Its final output
therefore remains

```text
complete=false
verdict=UNKNOWN
negative_claim_allowed=false
```

with at most a conditional stream verdict. A future cell negative needs an external finalizer that
live-verifies the upstream provider/crosscheck and proves that the composed stream equals the whole
canonical cell. Zero-stream, strict-subset and forged-row attacks are regression-tested. No genuine
multi-colour production cell was closed with the generic layer in this round.

Full receipt, cost, source-hash and test details are in `solb/SOLB_6_REPORT.md`.

## 8.36 `pro-reset` is proved: no standing hypothesis remains in the lemma stack  [V-orch]

Pro's phase-packet theorem, delivered in answer to `SEND_TO_PRO_23`. It was the **last** standing
hypothesis of the result.

### 8.36.1 The theorem

With `h` the number of reset-**bad** components (positive cycle rank, or a marked-loop vertex of
degree below five), `g = kappa - h` the reset-good ones, and
`eta = e - beta = eta_conn + eta_int + eta_rev`:

```
g <= 4(1 + h + eta)        hence      kappa <= 5h + 4(eta + 1)
h <= Delta + beta                     (each bad component eats a unit of Delta or of beta)
                           hence      kappa <= 5*Delta + beta + 4e + 4
with kappa = 24 - 4l + Delta + beta:  Delta + delta >= 5          = F1
```

**Verified here symbolically:** `5(Delta+beta) + 4(eta+1) == 5*Delta + beta + 4e + 4` identically, and
`24 - 4l + Delta + beta <= 5*Delta + beta + 4e + 4` is equivalent to `Delta + e + l >= 5` on every
`(Delta, e, l)`.

### 8.36.2 The step that was missing

Build an auxiliary graph on `Omega = union over good H of Omega_H`, where `Omega_H` is the set of
`Q`-orbits containing that component's cut states (`|Omega_H| <= t_H`). Add a spanning tree on each
`Omega_H`, one edge per internal chronological corridor of a bad component, and one edge per direct
good-to-good boundary of weight `>= 4`.

**Exact weight-3 good-to-good boundaries need no edge**, because the full-loop port theorem places
their two cut states in the *same* `Q`-orbit — that is what makes the edge count small enough. A
left-to-right induction over the block sequence proves the graph connected, and its edge count is
bounded by `h + eta`. So `q - 1 <= h + eta`, and since each `Q`-orbit holds exactly four states,
`g <= 4q <= 4(1 + h + eta)`.

### 8.36.3 Verification, and why the tier is `V-orch` not `V-2impl`

`pro/theorems/pro_reset_release/verify_pro_reset.py` reproduces his frozen output **byte for byte**
here, with 18 internal release checksums OK:

```
180 Q-orbits, all of size 4          720/720 skip-cycle premises, exactly two shared classes
720/720 full/full port cases         3,258 ribbon-tree embeddings, one boundary cycle each
2,785 abstract component-run words   8,355 eta-decomposition checks
```

Pro states the limit himself, and we record it as he put it: the checker validates every finite local
premise, but **the arbitrary-size connectivity statement is the graph induction in the note, and a
finite sweep cannot replace that universal bookkeeping argument.** The induction is short and
line-checkable. Hence `V-orch`.

The **four-hole** and **two-/three-hole** checkers arrived in the same release and both reproduce
their frozen outputs exactly, closing the two verification debts recorded in §8.33.5 and §8.33.7.

### 8.36.4 What this changes, stated precisely

`lemma:anomaly-ledger` promotes to `V-orch`: its content decomposes into `H2'` (= `pro-L2` +
`pro-L3`, both proved), `pro-reset` (now proved), and the `F_r` arithmetic over `table:M`
(`V-2impl`). **Nothing `L`-tier remains beneath it.**

So the fourteen `L`-tier items the audit started from are gone, and with them every standing
hypothesis. `a(6) >= 871` nonetheless still reads `L`, and it is worth being exact about why the
reason has changed:

```
before:  the lemma stack contained unproved structural hypotheses
now:     three cell-class certificates have not been REPLAYED here --
         cellclass:d3-l2 (3 cells), d3-priced (17), d3-s1-dead (1)
```

Those are Pro-executed cell certificates whose arithmetic we record but whose enumerations we have
not re-run; none of their dependencies is below `V-orch` any more. That is a replay debt, not a
mathematical one, and it is tractable in a way the previous liability was not.

The honest publication sentence is now:

> **`a(6) = 872`, conditional on the cell enumeration alone** — at that point 24 open cells plus
> replay of three `delta = 3` cell-class certificates. (The replay debt was cleared in §8.37 and the
> count is now 21 — §8.39.)

## 8.37 The `delta = 3` replay debt is cleared; `a(6) >= 871` leaves `L`  [V-orch]

Independent checkers for all three `delta = 3` cell classes, built from `src/` primitives and
importing nothing of Pro's pipeline. Shared module `src/d3_cert_lib.py` self-checks against
`port_macros` — the 720x720 weight-2 successor scan, `h` order 5 and loop-preserving, macro supports
matching `Aq` on all 3,600 `(z,q)`, and `M(0..9) = 4,4,7,7,10,10,11,13,14,15` with node counts
identical to `port_macros` (4/11/43/149/536/1850/6300/19979/64021/199245).

| class | cells | reproduced |
|---|---:|---|
| `d3-s1-dead` | 1 | `F_4(4)=22<23`, `F_5(1)=20<22`; kernels 4/6/6 and 135/224/242; layouts 1300/125/25; **176,079** `C_0` candidates and **1,147,992** oriented second-kernel trials -> **0** residuals |
| `d3-l2` | 3 | kernels 4/6 and 135/224; kernel-splits 96/36/3240/1344 -> **0** `C_0` chains; `s=4` 5,040 -> **0**; `s=2` 12,960 -> 1,440 -> 1,200 -> **0** |
| `d3-priced` | 17 | 60 cells -> 4 -> 15 -> 18 -> **23 open**; at `kappa <= j + F_{1+2j+x}(Delta)` exactly **17 die** |

Two things strengthen beyond a bare replay. `d3-s1-dead`'s kernel catalogues were re-run with the
*improper* successor `shift^2(u)` allowed and came back **identical** — so its `all-objects` tag is
earned rather than inherited, and that step needs no properness theorem at all. And at `d3-l2 s=1`
the metric and proper successor relations give the same catalogue, with the zero total because the
supports must partition all 120 rotation classes exactly (`111+9`, `112+8`).

### 8.37.1 `d3-priced`: the evidence was unrecorded, not thin — and one archive correction

Its whole recorded justification had been *"Die even at paranoid `c=2j` pricing. Reproduced by us."*
Re-deriving `M` and re-implementing the cell enumeration plus F1/F2 from their statements confirms
the claim exactly, and it is now the **best**-evidenced of the three — pure arithmetic over a
re-derived `M`, no search anywhere.

**The real content is not the number 17 but a set identity:** the six survivors are *precisely* the
cells the other three `delta = 3` rows own — `(2,1) s=1`, `(2,1) s=2,3`, `(1,2) s=1,2,4`. A matching
count alone would prove nothing; the partition matching is what does.

> **Correction: the margins at paranoid pricing are `1-8`, not `3-8`.** Three cells die by exactly
> one. MATH 8.27.1's "margins 3–8" was the `c = j` row, which 8.28.1's revisit counterexample had
> already invalidated. Recorded on the row.

### 8.37.2 Where the rung now stands, and the new binding constraint

All three rows are `V-orch` with checkers, and **no `L`-tier row remains anywhere beneath rung 871**.
The rung leaves `L` and lands at **`receipts`** — deliberately not `V-orch`, because the counts match
Pro's *exactly*, and by this ledger's own criterion identical counts are code-level rather than
tree-level independence.

The binding constraint is now `cellclass:s0-uncovered`: **10 `s = 0` cells (3 of them at
`delta = 3`) dead on single-sided receipts from an outside engine** — no two-way agreement, never
re-run here. That is the next thing to clear, and it is a different kind of debt from the one just
paid: not an unreplayed certificate but an unreplicated engine.

The publication sentence therefore reads:

> `a(6) = 872`, conditional on the cell enumeration alone **and** on three `delta = 3`, `s = 0` cells
> whose only evidence is an outside engine's receipts.

### 8.37.3 The same debt exists one level up

`cellclass:d4-priced` (18 cells, `L`, no checker) is structurally identical — its "68 -> 50 at
paranoid pricing" reproduces with the same one-liner, but needs `table:M` for `B = 10..14`, and
`B = 14` is out of reach in Python. Flagged, not done. **Done in §8.38** — and the "out of reach"
estimate was wrong.

Also promoted this round, now that Pro's standalone checkers arrived and reproduce byte for byte
here: `cellclass:d4-twothree-hole` and `cellclass:d4-fourhole-j1` to `V-2impl`. The `six_hole`
checker has still not arrived, so `cellclass:d4-sixhole-j1` stays at `L`.

## 8.38 `cellclass:d4-priced` replayed: the `delta = 4` column has no hole either  [V-orch]

`src/verify_d4_priced.py`, the `delta = 4` twin of §8.37.1, reusing the cell enumeration and the
F1/F2 filters that `verify_d3_priced.py` re-implements from their statements — imported rather than
copied, so the two files cannot drift — and cross-checking both against `profile_table`. The funnel:

```
115 cells  ->  5 at l = 0        (cellclass:l0)
           -> 14 killed by F1/F2 (cellclass:filters)
           -> 10 at s = 0        (s0-covered 3 + s0-uncovered 7)
           -> 18 at e = 0, s > 0 (cellclass:e0-d34)
           -> 68 open  ->  18 dead at kappa <= j + F_{1+2j+x}(Delta), margins 1-4
```

Every count matches its ledger row, and **all eighteen kills have `j = 0`**: paranoid pricing kills
nothing that has an anomalous component to charge for. That is the structural reason the `delta = 4`
frontier is exactly the `j >= 1` part of the column, and why no pricing strength was ever going to
finish it.

### 8.38.1 The set identity, which is the actual content

As at `delta = 3`, the number 18 proves nothing by itself; the partition does. The 50 survivors are
exactly the cells the other fourteen `delta = 4` rows own, plus the 24 still open:

| owner | survivors it claims |
|---|---|
| `d4-ties-dead` (5) | `(1,3) s=1,2,3,4` and `(2,2) s=2`, all `j=0` |
| `d4-tie-repaired` (1) | `(1,3) s=7 j=0` |
| `d4-l3-highs` (3) | `(1,3) s=12,13,14 j=1` |
| `d4-l3-support` (2) | `(1,3) s=10,11 j=1` |
| `d4-l3-s5..s9-j1` (5 rows) | `(1,3) s=5,6,7,8,9 j=1` |
| `d4-onehole-maxsplit` (2) | `(3,1) s=4`, `(2,2) s=9`, `j=1` |
| `d4-twothree-hole` (4) | `(3,1) s=2,3`, `(2,2) s=7,8`, `j=1` |
| `d4-fivehole-j1` (1) | `(2,2) s=5 j=1` |
| `d4-fourhole-j1` (2) | `(3,1) s=1`, `(2,2) s=6`, `j=1` |
| `d4-sixhole-j1` (1) | `(2,2) s=4 j=1` |
| **`d4-anomalous` (24, open)** | `(1,3) s=1..4 j=1`; `(2,2) s=1,2,3 j=1`; `(2,2) s=1..9 j=2`; `(3,1) s=1..4 j=2`; `(3,1) s=1..4 j=3` |

No cell is claimed twice, no claimed cell is in fact dead, every row's `count` field equals the
number of cells attributed to it, and the residue is exactly 24 with every member at `j >= 1` — which
is what `d4-anomalous`'s own note says it is. The ownership map also reproduces that row's recorded
`50 -> 44 -> 41 -> 39 -> 38 -> 36 -> 32 -> 31 -> 29 -> 28 -> 27 -> 26 -> 25 -> 24` sequence from the
row counts alone.

### 8.38.2 What is taken on trust — and the "out of reach" estimate was wrong

`delta = 3` needed `M(B)` only to `B = 9`; `delta = 4` reaches `B = 14`, and each unit of `B` costs
roughly `3x`. The default run re-derives `M(0..10)` by unpruned chain enumeration in **4s** and reads
`M(11..14) = 17, 19, 19, 22` from `table:M`. That is a real dependency, now recorded in the row's
`deps`.

But the cutoff is not a guess: **the largest `Delta` among the 18 dead cells is 10**, and the checker
*proves* the kills are table-free rather than asserting it — it recomputes the entire dead set against
a table truncated at the cutoff, where any access above it returns `None`, and gets the same 18. So
`table:M` carries **none of the kills** and only **8 of the 50 survivors**: `(1,3) s=1,2,3,4` at
`j = 0,1`, whose `Delta = 11..14`.

§8.37.3's "`B = 14` is out of reach in Python" was wrong by an order of magnitude. `--rederive 14`
was **run, and passes every check with nothing on trust**: the unpruned enumerator returns
`M(10..14) = 16, 17, 19, 19, 22` in **290s**, agreeing with `table:M` digit for digit, so the whole
row can be taken off the table at will. The fast default is a runtime choice, not a limit.

That is worth noting on `table:M` itself, where `B >= 10` had been Python-plus-C-port: those five
budgets now also reproduce under `d3_cert_lib.m_table`, a differently-written chain search. It is
*not* claimed as a fully independent third implementation at these budgets — that enumerator
cross-checks its macro supports against `port_macros`, so the low-level semantics are shared — and
`table:M`'s tier is unchanged.

### 8.38.3 Free cross-checks, and what does not move

Everything §8.27 quotes about `delta = 4` reproduces: the `c = j` row (25 of 68), the `c = 0` row
(6 of 68), that those six are exactly §8.27.2's six exact ties at the quoted `Delta`, that each sits
at exact equality `kappa = cap`, and §8.27.2's attaining-splits column — `(7,7) (10,4) (12,2) (14,0)`
at `(1,3) s=1`, `(9,4)`, `(8,4)`, `(7,4)`, `(4,4)`, and `(4,2,2) (4,4,0)` at `(2,2) s=2` — regenerated
by `maximizing_splits` rather than read.

**No rung moves.** `rung:872` stays `sketch` because `cellclass:d4-anomalous` (at that point 24 cells;
21 after §8.39) is still open, and that is the only thing standing between this column and the rung.
What changed is that the `delta = 4` bookkeeping is now checkable: if a future kill lands, the
partition check tells us immediately whether the column closed or a cell went missing.

### 8.38.4 It caught its first drift the same day  [2026-07-27]

The claim above was tested sooner than expected. This checker was authored against a 24-cell residue
and did not know about `cellclass:d4-l2j1-column`, which §8.39 had already recorded — so on the next
full sweep it failed exactly as designed, with a residue of 24 against a ledger count of 21.

The repair was `OWNERS` plus one `ANOMALOUS_SEQUENCE` entry, and it exposed a **second, worse**
defect that no count check would have found: `cellclass:d4-anomalous`'s recorded reduction string read

```
44 -> 41 -> 39 -> 38 -> 36 -> 32 -> 31 -> 29 -> 28 -> 24 -> 21 -> 27 -> 26 -> 25 -> 24
```

— the column's `24 -> 21` spliced into the *middle* of the chain rather than appended, leaving a
sequence that decreases, jumps back up to 27, and ends on a stale 24. Both endpoints were defensible
in isolation; only the chain was wrong. Corrected to

```
44 -> 41 -> 39 -> 38 -> 36 -> 32 -> 31 -> 29 -> 28 -> 27 -> 26 -> 25 -> 24 -> 21
```

and the checker now reproduces it off the ownership map, so the string cannot drift from the rows
again. The partition is `29 named + 21 anomalous = 50`.

## 8.39 The `(2,2) j=1 x=1` column is finished: 24 -> 21  [L]

Pro's twelfth, thirteenth and fourteenth cells. `s = 3, 2, 1` at `Delta = 7, 8, 9` are all
canonical-UNSAT, and **the family disappears entirely.** With `(3,1) j=1 x=2` already gone, what
remains outside the `(1,3)` column is now wholly multi-occurrence / multi-colour territory.

`kappa = 16 + Delta + beta`. **Verified here, the capacity structure:**

```
s=3, Delta=7   beta=1:  F_3(7) = 21 < 23 = kappa-1                      DEAD
s=1, Delta=9   beta=1:  F_3(9) = 24 < 25                                DEAD
                        -- and independently, a cyclic component needs surplus >= 2, but s=1 gives 1
s=2, Delta=8   beta=1:  F_3(8) = 24 vs kappa-1 = 24    EXACT EQUALITY -- NOT killed by capacity
```

That last line is the interesting one, and it explains the shape of his proof: at `s = 2` the
counting does not reach, so he argues structurally instead. Total surplus 2 with cycle rank 1 forces
a **full two-loop unicyclic component** — two loop vertices, two shared rotation classes, all ten
incidences selected, all surplus consumed by its single cycle. We independently confirm there are
exactly **360** marked-loop pairs sharing two rotation classes; he builds each one's complete metric
transition digraph, **allowing both proper and improper weight-2 transitions**, and finds **zero**
one-block Hamiltonian traversals of the ten arcs.

The `beta = 0` branches follow the architecture of his `s = 4..9` results — mandatory support, then
exact small-kernel enumeration:

| cell | branch | result |
|---|---|---|
| `s=3` | `Delta_A=0` | 1,464,480 configs -> 107,670 -> 30,406 -> 9,223 -> **0** |
| | `Delta_A=1` | R1 526 rows / 466 constraints; 100 trees, 60 fixed-start covers, **0** completions |
| | `Delta_A=2,3` | R1 empty |
| `s=2` | full `A`, four slots | 2,751,840 configs -> **0** |
| | full `A`, three slots | 64 and 192 residuals, all killed by mandatory support |
| | one-hole `A` | 120 trees, 80 covers, **0** completions |
| `s=1` | full `A`, 4 singleton kernels | 27,264 configs -> 2,280 -> 949 -> **0** |
| | full `A`, 135 two-loop kernels | **0** by complementary-mask join |
| | one-hole `A` | 230 two-path kernels; 5,520 and 49,680 configs -> **0**; 1,773 layouts -> **0** |

### 8.39.1 The load-bearing shortcut, and why it is sound only where he used it

At `s = 1` the four-slot full-`A` case uses an exact **complementary-class-mask join**. It is exact
because a full two-loop component owns 9 classes while the 24 clean singleton macros carry
`5*24 - 9 = 111`, and `111 + 9 = 120` — every rotation class. So disjointness *forces* the clean mask
to be the exact complement, and the join is a lookup rather than a search.

**He deliberately did not apply it to the four singleton kernels**, because there a hidden two-loop
clean component could own four additional classes and the complement is not forced; those he checked
by direct pairwise-disjoint search. That distinction is the difference between a sound shortcut and an
unsound one, and it is why the release is split into separately auditable branch checkers rather than
one monolithic process. We reproduced the `111 + 9 = 120` arithmetic and the 360-pair count; the
enumerations themselves are not replicated here, so the row is `L` pending the release
(`l2_j1_column_release`, not yet downloaded).

### 8.39.2 Frontier

```
(1,3) j=1 x=0   4        (2,2) j=2 x=0   9
(3,1) j=3 x=0   4        (3,1) j=2 x=1   4        total 21
```

**209 cells, 188 dead, 21 open.** Fourteen from Pro across nine rounds, four from the compute
pipeline. Every one of the 21 now has `j >= 2` or lies in the `(1,3)` column.

## 8.40 SF0 is decisive only through resource arithmetic — the negative that redirects the campaign  [V-orch]

The separator layer was built to produce **cell zeros**: for a cell's complete skeleton list, either a
cited kill or an empty reference join for every skeleton. It has now been run to completion on the
four live `(3,1) j=2 x=1` cells, and the answer is that **it cannot get there.** That is the most
useful thing this round produced, and it is worth stating before the machinery that establishes it.

### 8.40.1 The P4 audit: sound, but the record could not prove it

Pro's warning (relayed in `table:separator-skeletons`) was that *"forget the interior anomalous
exit"* must not be taken literally — an existentially unrestricted exit must still **exist as a
field** wherever it participates in a checked boundary, or the local checker is validating something
weaker than it claims. Our P4 rule was phrased exactly the way he cautioned against.

**The audit found no live soundness bug.** Every boundary in the factorised model falls into an
exhaustive taxonomy, and no interior anomalous exit participates in a checked boundary:

| boundary | treatment | direction |
|---|---|---|
| clean-chain exit → occurrence start | checked exactly (`W3S` / `chain_before`), using the *chain's* exit | exact |
| occurrence exit → chain start; occurrence → occurrence across an empty sub-slot | relaxed to a free 720-start | **superset** |
| segment exit → next segment start | always checked by the joiner; exit always present (tail-chain or P5-enumerated) | exact |
| route end | no boundary | — |

So the relaxation lands only where nothing reads it. But the caution still bites, for a reason that is
about the *record* rather than the mathematics: there was **no field and no checker** that would stop
a later provider from tightening P4 and silently inheriting a relaxation it no longer makes. Worse,
`physical_exit` at the route end carried a sentinel — a wrong value in a rightly-named field.

Repaired: P4 is restated existentially; records carry `occurrence_exits[]` (null exactly where the
exit commits to nothing, the permutation where it is load-bearing) and `physical_exit_role` ∈
{`chain-exit`, `occurrence-exit-enumerated`, `route-end-sentinel`}; and `local_check_record`
recomputes each record from its own source description and **refuses** one that hides or over-commits
an exit.

`p4_containment_audit.py`, reproduced here from a cold start in 33.7 s over 7 synthetic skeletons
spanning all three families:

```
22,681 fixed-port records and 372 fixed-port joined routes -- all contained
last frontier's exit provably unread  (corrupt it: 17,280 and 86,400 joined tuples unchanged)
chain_after/before/between subset free orbit on 1,736 chains
checker refuses all four mutilations (drop exits / wrong role / corrupt masks / forget load-bearing)
reduction agrees with Pro's UNMODIFIED join_frontiers on 4 branches
```

### 8.40.2 The projection, and why port-tightening was the wrong scale route

The unresolved scale caveat — open frontiers carrying `x720` port factors, real cells plausibly
`1e6`–`1e8` records per segment — is **resolved, and not by tightening ports.**

`verify_join` reads a record through only nine fields (**R**); it demands exact resource totals
(**S**); and for a fixed layout and chain assignment the open policy's output is a **rectangle** in
`(start, exit)`, with interior occurrence starts absent entirely (**P**). Hence *the port dimension
contributes a factor of one.* Two further exact reductions: the last segment has no exit (**E**), and
adjacent equal-spec anonymous sub-slots are interchangeable (**I**). Streaming the larger side against
the smaller turned a 133 s memory-guard failure into **4 ms**.

The argument against the alternative is worth recording: tightening ports would buy nothing the
projection does not already buy, and **every tightening is a new place an under-generating producer
can hide.** Relaxations are safe for kills; restrictions are not.

### 8.40.3 The cell-zero ledger, and Corollary L

Scope narrowed to the four live cells; Pro's one-colour-in-three-blocks kill (`gap:j2-onecolour-dead`)
enters as a cited `dead_by` tag on `e3_l1_s1_j2`.

```
cell           skeletons   dead(cited)   alive   EMPTY   BUDGET
e3_l1_s1_j2        245          20        225       0      225
e3_l1_s2_j2        298          12        286      92      194
e3_l1_s3_j2        207          33        174      68      106
e3_l1_s4_j2        108          55         53       0       53
                   858         120        738     160      578
```

Every `EMPTY` is `via: layout-zero` — **Corollary L**: `verify_join` requires `sum deficiency =
D_clean` and `sum component_count = N_clean`, so if no assignment of `(b, L)` to the route's sub-slots
meets both, every shard and hence the join is empty. Pure resource arithmetic, no search.

Two independent confirmations, both re-run here:

- the driver's `check` subcommand re-derives all 160 by a **different algorithm** — early-exit witness
  DFS rather than the counting DP — with `ok: true`, `problems: []` on all four ledgers;
- the exact-total cost probe reports `zero_exact_layouts` = `0, 92, 68, 0`, matching cell for cell.

**The nonemptiness hypothesis is not load-bearing.** Corollary L as implemented requires a nonempty
slot in every pure-clean segment, and "pure-clean segments are nonempty" is an *unproven* hypothesis.
Recomputing the whole sweep with that constraint **dropped entirely** gives `0, 92, 68, 0` again —
160 = 160. No kill depends on it. (Checked independently here, not taken from the agent's report.)

### 8.40.4 The negative, which is the point

For a live undecided skeleton of **each** of the four cells the reduced join is **NONEMPTY**, with the
witness certified by Pro's unmodified `verify_join`:

```
e3_l1_s2_j2  SF0-0a17edca2267f246   N=22 D=2   NONEMPTY   1.5 s
e3_l1_s3_j2  SF0-4ac5d4f59f3dd17f   N=21 D=2   NONEMPTY  36.7 s
e3_l1_s4_j2  SF0-1f466aaefdbae6e6   N=20 D=0   NONEMPTY   2.7 s
e3_l1_s1_j2  SF0-07a13bce938b024b   N=22 D=0   NONEMPTY   0.0 s   <- the two-two-block shape
```

A `NONEMPTY` verdict is emphatically **not** a route and not a SAT claim: at SF0 neither
clean-vs-kernel disjointness nor kernel-internal legality is enforced. It is an R1/R2 residual. But
for the purpose the layer was built for it is decisive in the wrong direction — a skeleton that joins
nonempty is a skeleton SF0 cannot kill.

The cost re-measurement kills the hope that more compute closes the gap. `Delta <= 4` does **not**
make these tractable; the driver is `N_clean in [19,22]`, and chain products run `1.9e14` to `6.9e22`,
median `3.5e19`. On `e3_l1_s1_j2` the cheapest-by-chain-product skeleton did not decide in 20 M nodes
(317 s) — the shape that decides instantly is a different one, so even *choosing* what to run there is
not cheap.

> **SF0 is decisive only through resource arithmetic; on everything else it returns residuals.
> Building a bigger SF0 joiner will not produce a cell zero. The kernel has to enter.**

`cell_zero_claim` is `false` on all four ledgers and 578 skeletons read `BUDGET`. That is the honest
outcome and the driver is written to refuse to overstate it.

### 8.40.5 What is inherited, and where an unsound `complete=true` would hide

Recorded because these are the places the layer would fail silently, not because any is known bad:

1. **P1 gauges the first anomalous occurrence, not the route start** — valid only because `S_6` is
   transitive on the 720 and the quotient is taken exactly once. Load-bearing and inherited unchanged.
2. **Every non-separator block junction has weight exactly 3.** If a legal route could have a weight-1
   or -2 junction, P2 becomes a *restriction* and the whole layer is unsound. **The single largest
   inherited assumption**, not re-derived here.
3. Pure-clean segments nonempty — flagged, then measured: zero kills depend on it (§8.40.3).
4. `clean_permutation_mask` / `clean_incidence_mask` are always 0, so predicate 5's
   permutation-disjointness is unenforced. A relaxation: sound for kills only.
5. `reduced_segment` now **refuses** to run under a restricted harness port universe rather than
   silently under-generating, since the rectangle reduction does not model the producer's chain-start
   filter.

### 8.40.6 The restricted battery, and two entries that were worth nothing

10/10 at a declared 12-port universe (size 24 was abandoned — one entry hit 1.8 GB and climbing on a
machine with no headroom): 563,191 joined routes, sequential == joined exactly, all per-segment
multisets matching.

**Entries 2 and 5 returned `0 == 0`.** A route identity over zero routes is not evidence that the
factorisation is faithful, so both now carry `route_identity_vacuous: true` and record `pass: false`
despite `checks_ok: true`; their segment cross-checks (730,104 and 26,220 records) remain informative
and are not discarded. Seeding weight-4 predecessors of `123456` into the harness port set converted
several other previously-vacuous entries. Full-universe battery after all edits: 3/3, 103,680 routes.

Both counts reproduce here exactly.

### 8.40.7 Frontier

**Unchanged: 209 cells, 188 dead, 21 open.** This round moved no cell — it removed a strategy. The
160 skeleton kills are real and permanent (SF0 containment: an empty join kills a skeleton for every
future kernel refinement), but they are 160 of 738, and the survivors are exactly the ones that need
what SF0 does not model.

## 8.41 The first two-colour cell falls, metrically: 21 -> 20  [V-orch]

`(3,1) s=1 j=2 x=1` — cell `(e,l,s,Delta,j,x,beta) = (3,1,1,4,2,1,0)` — is **empty**. Pro's fifteenth
cell, and the first that is not a one-colour argument.

Two things make it different from everything above it in this chapter. It is a **metric / all-object**
kill, so it routes through neither `scope:canonical-suffices` nor `lemma:H2-prime`. And it is the
first result to execute, rather than restate, the verdict recorded in `gap:two-colour-needs-enumeration`:
there is no non-interleaving theorem, the two-colour sector has to be ground out — so he ground it out.

### 8.41.1 The structural reduction, which is short

At `s = 1` the class surplus is one, and three things follow immediately:

- a genuine improper weight-2 transition needs **three** distinct selected generators in one rotation
  class — the source cut `x`, the next cut `y`, and the target `shift(y)` — costing surplus `>= 2`.
  So every weight-2 transition is proper. (This is our `thm:s1-proper`, arrived at independently.)
- an incidence cycle contains at least two split class vertices, so `beta = 0`;
- component surpluses sum to one, so every component has one or two marked loops, and **at most one**
  component has two.

With `kappa = v - s = 24` and `B - kappa = j = 2`, the block-multiplicity partition is exactly one of

1. one component in three blocks, or
2. two distinct components in two blocks each.

There is no third case, and that dichotomy is the whole proof strategy.

### 8.41.2 Both branches, and their frozen ledgers

Branch 1 was already dead — it is `gap:j2-onecolour-dead`, recorded when it told us where to point the
next round:

```
normalized three-block kernels    1,092
kernel/layout pairs             104,832
nonempty port systems             8,952
accepted region extensions        3,818
complete residuals                    0
```

Branch 2 is new. Up to renaming the colours the chronological words are exactly `HHKK`, `HKHK`, `HKKH`
— fix position 0 to `H`, choose which of the remaining three positions carries the other `H`. Three
words times three kernel-type assignments `(S,S)`, `(T,S)`, `(S,T)` — at most one colour may be a
two-loop tree, since total local surplus is one — times eight surviving `(Delta_H, Delta_K)` rows:

```
logical branches                     24
reproducible shard jobs              34
layout/kernel visits         12,113,241
pre-region records            7,255,322
oriented K-kernel trials    135,162,624
complete visible routes               0
complete residuals                    0
```

The relaxation he declares is in the right direction: hidden full-tree decorations of clean macros are
omitted, which **enlarges** the candidate universe, so zero remains conclusive.

### 8.41.3 What we replayed, and what we did not

Both archive SHA-256s match the published values; all **54** internal checksums verify; and a fresh run
from source reproduces the frozen ledger **exactly** — every one of the 24 branch aggregates, all 34
job counts, and all five stat sums including the `135,162,624`. 134 s wall, 376 s CPU at six workers,
313 MB peak, no swap. The one-colour branch reproduces `104,832 / 8,952 / 3,818 / 0` in 0.54 s.

One cross-consistency is worth recording because nothing was fitted to it. His `d = 0` kernel counts
are singleton-loop `4` plus two-loop-tree `135` = **139** — exactly the "139 normalized repeated
kernels" recorded from his *separate* `(3,1) s=1 j=1 x=2` enumeration in `cellclass:d4-fourhole-j1`.
Two independent enumerations, months apart in the campaign's internal time, agreeing on a number
neither was tuned to produce.

**The tier is `V-orch`, not `V-2impl`, and the reason is worth being precise about.** This is a replay
of *his* codebase — ledger-exact, but one implementation. We have no independent proper-two-path-cover
enumerator, so the kernel catalogue

```
singleton loop   Delta_H = 0,1,2,3 :   4    6    6    4
two-loop tree    Delta_H = 0,1,2,3 : 135  224  242  212
```

and the geometry/layout census (99 geometries / 70,875 layouts at `(0,0)`, with the `(1,2)`, `(2,1)`
and `sum >= 4` rows zero by exact capacity and endpoint-safety) are **not** reproduced here. Those are
the load-bearing finite objects; replaying the driver that consumes them is not the same as checking
them.

### 8.41.4 The sharpest thing this says about §8.40

`e3_l1_s1_j2` is the cell where the SF0 layer did **worst**: 245 skeletons, 20 dead by Pro's cited
one-colour kill, 225 alive, and **zero** killed EMPTY. Resource arithmetic bought nothing there at all.

That is the cleanest available statement of `gap:sf0-not-decisive`: on the one cell where SF0 was
completely powerless, finite joint-kernel enumeration was decisive. The layer's live scope drops to
three cells — `e3_l1_s2_j2`, `e3_l1_s3_j2`, `e3_l1_s4_j2`, **613 skeletons, 100 dead, 513 alive** — and
all 160 of its permanent EMPTY kills live in `s=2` and `s=3`, so none is lost.

What this does *not* establish: `s = 1` is the cheapest member of its family — smallest surplus, `beta`
forced to zero, every transition proper. At `s = 2, 3, 4` the `beta = 1` branches are live and
transitions need not be proper. That the same enumeration survives there is a hope, not a result.

### 8.41.5 A silent exclusion, found by trying to write it down

Supplying Sol-C's fail-closed coverage manifest with an authoritative per-cell live-`beta` input turned
up something that had been sitting under the whole campaign unnoticed.

`cells_39.json` emits, per cell, a list of `beta` branches. Every downstream consumer — the separator
skeleton enumerator, its `complete` flag, and every SF0 containment kill — is complete only **relative
to that list**. Checked against all 39 cells with zero mismatches, the list is exactly

```
beta <= min(j, s - 1)
```

The `beta <= j` half is `thm:confinement`. **The `beta <= s - 1` half has no citation anywhere**, and
the file carries no provenance field at all. It bites visibly once in the live frontier: `e3_l1_s2_j2`
has `beta = 2` in neither the live nor the dead list — not alive, not dead-by-citation, simply never
emitted.

It is almost certainly true, and the argument is visible: an incidence cycle needs at least two split
class vertices, so `beta >= 1` requires `s >= 2`, and each further independent cycle needs one more,
giving `beta <= s - 1`. §8.41.1 above is Pro stating **exactly the `s = 1` base case**. But the general
form has never been written down or checked, and excluding `beta` branches *shrinks* the enumerated
universe — the unsound direction for a zero.

Recorded as `gap:beta-le-s-minus-1` with a checker that pins the rule to the artifact, so at least the
artifact cannot drift from the rule while the rule waits for its proof. Sol-C has been told to carry
the one live instance as a **named hypothesis** rather than invent a citation, and to start on
`e3_l1_s3_j2` and `e3_l1_s4_j2`, whose partitions of `{0,1,2}` are complete unconditionally.

### 8.41.6 Frontier

```
(1,3) j=1 x=0   4        (2,2) j=2 x=0   9
(3,1) j=3 x=0   4        (3,1) j=2 x=1   3        total 20
```

**209 cells, 189 dead, 20 open.** Fifteen from Pro across ten rounds, four from the compute pipeline.
The three `(3,1) j=2 x=1` cells are now the only ones in the entire frontier with a separator at all —
every other open cell has `x = 0`. All three have `x = 1`, so the single ordered composition of `x` into
parts `1..3` is `[1]`, and no multi-separator geometry survives anywhere.

## 8.42 The whole `(3,1) j=2 x=1` family dies, and with it every `x >= 1` cell: 20 -> 17  [V-orch]

Three cells in one round — `s=2`, `s=4`, `s=3` — finishing the family whose `s=1` member fell in
§8.41. The consequence is larger than three cells:

> **There are no `x >= 1` cells left.** All 17 survivors have `x = 0`. Nothing that remains needs
> long-connector factorization.

### 8.42.1 A frontier correction, which is Pro's own

His `s=2` and `s=4` summaries each reported `20 -> 19`, both off the same stale baseline; he audited
the running count himself when delivering `s=3` and corrected it. The true chain is

```
20  -(s=2)->  19  -(s=4)->  18  -(s=3)->  17
```

which is what the ledger records. Worth noting because it is the second time this round that a count
was wrong in a way no individual result was wrong — and both times it was caught by re-deriving the
chain rather than by reading either endpoint (cf. §8.38.4).

### 8.42.2 `s = 2`: relaxation four times, then exactly one extra condition

`kappa = 24 - 4l + Delta = 23`, `B - kappa = j = 2`; two-/three-hole kills `beta = 1, 2`.

One component in three blocks dies before any port selection — at every anomalous deficiency
`d_A = 0,1,2,3` the endpoint-safe chain-capacity table gives **zero** viable layouts.

For two components in two blocks each, the exact clean-layout calculation leaves five allocations —
`(0,0)` at 45 geometries / 15,240 layouts, `(0,1)` and `(1,0)` at 15 / 1,050, `(0,3)` at 4 / 4,
`(3,0)` at 8 / 8 — with every split involving deficiency 2, and `(1,1)`, empty. Four of the five die
after **discarding the anomaly support entirely**, keeping only physical starts and exits, exact
weight-3/4 junctions, clean-chain records and clean disjointness:

```
(0,3)      8,712 prefix x     1,555,092 suffix  ->  0
(3,0)    473,472        x    35,698,056         ->  0
(0,1) 43,288,872        x   370,971,295         ->  0
(1,0) 81,660,096        x 1,568,098,601         ->  0
```

the two large cases sharded `200 x 200 = 40,000` ways each, every shard zero.

**The full/full branch is the interesting one**, because the pure port relaxation there produces false
residuals. He restored exactly one necessary condition and no more: a full component's boundary loops
are full, so each physical block start owns its marked-loop vertex and all five rotation classes
incident with it, mutually disjoint between the two components and from every clean mask. That gives
`6,472,296` prefix / `5,344,959` suffix / **0** residuals. A realizable full component may own *more*
than these forced incidences but never fewer, so the zero survives.

### 8.42.3 `s = 4`: a tightness contradiction, and the trap he had to close

`5 beta <= 3 Delta + 4 delta + 5j - 20 = 9`, so `beta in {0,1}`, and `beta = 1 = j - 1` is already
dead by one-hole/maximal-split. **All four of those numbers reproduce from our own tables.**

One component in three blocks dies by pure arithmetic, with no enumeration at all. `kappa = v - s = 21`
leaves 20 clean components; at most five exact chain slots carry total deficiency at most one; and
`M(0) = M(1) = 4` gives

```
F_5(1) = 20      F_4(1) = 16
```

Twenty needed against `F_5(1) = 20` is *exact equality*, and `F_4(1) = 16 < 20`, so everything is
forced: five nonempty slots, four components each, all three occurrences internal and separated, the
weight-4 edge inside a clean region. At most one slot carries deficiency, and one deficient slot
touches at most two of three occurrences — so some occurrence abuts four consecutive **full**
components. The forward/reverse four-full wall then forces that boundary loop to omit `>= 3`
incidences against a total budget of `Delta = 1`. Contradiction.

**The trap.** A proper-only model is *not* sufficient here, because a one-hole component split into
two blocks **can use an improper weight-2 transition**. Rather than assume the `P^q` relation he built
the complete physical-port catalogue — every one-hole tree with `|L_H| <= s + 1 = 5`, the unique
deficient loop and missing incidence, every full-tree attachment, the exact metric transition digraph,
every proper *and improper* weight-2 transition, every acyclic spanning two-path cover, both
normalized first blocks:

```
loops           1        2         3          4           5
rooted states 720   10,080   170,640  2,934,720  50,107,680
kernels         4      126     3,318     77,444   1,670,256
covers          6      224     6,202    148,376   3,245,404
using a skip    0        0        40      1,640      44,080
```

Deduplicating gives exactly **3,246** normalized two-block port tuples. The skip column is the point:
improper transfers are not hypothetical — they appear from three loops up. Any future `j >= 2` work
that assumes `P^q` without checking this is wrong, and the 17 remaining cells are all
multi-occurrence, which is precisely where that trap lives.

### 8.42.4 `s = 3`: the same machine, one cell smaller

`kappa = 22`, `B - kappa = 2`, two-/three-hole kills `beta = 1, 2`. One component in three blocks:
zero viable layouts at anomalous deficiency 0, 1 and 2. Two components in two blocks: capacity permits
only `(0,0)` 45 / 3,465 and `(0,1)`, `(1,0)` 6 / 30, with `(0,2)`, `(2,0)`, `(1,1)` empty.

Full components were relaxed to **all 720** second cut states after normalizing the first start —
forgetting hidden support and realizability, hence a superset. One-hole components reused the same
3,246-record catalogue, which at `s = 3` is strictly larger than necessary since a real tree component
there has at most four loop vertices.

```
full/full        720 jobs -> 2,494,800 configs -> 2,326,112,640 K-port trials -> 0
full/one-hole    720      ->    21,600         ->   614,701,512               -> 0
one-hole/full  3,246      ->    97,380         ->   313,588,800               -> 0
```

### 8.42.5 What we verified

All eight archive SHA-256s match the published values. Internal checksums: **1,227** for `s=2` — the
largest set in the campaign — 29 for `s=3`, 44 for `s=4`, zero failures anywhere. Every
`verify_release.py` returns `whole_cell_empty: true`, with `s=2` also reporting
`frozen_subcases_checked: 120,000` (exactly `3 x 40,000`, reconciling with the sharding description)
and `geometry_table_checked: true`, and `s=3` reproducing its geometry table exactly.

The scalar claims all reproduce from **our** tables, not his: `kappa = 23, 22, 21`; the F2 bound
`= 9`; `F_5(1) = 20`, `F_4(1) = 16`, `M(0) = M(1) = 4`; and the tightness of `20` against `F_5(1)`.

One cross-check nothing was fitted to: `s=3` and `s=4` are separate releases with separate checksum
sets, and both report `onehole_ports: 3246`.

**Not replayed:** the C++ exhaustive joins and the port-catalogue generator. Tier `V-orch` on all
three. `s=2` was `L` for an hour — its archive was the one of the four that did not arrive on the
first request — and moved to `V-orch` when it did.

### 8.42.6 Three layers of our own machinery just became moot

This is the part worth sitting with. Over the preceding rounds we built, verified, and documented:

- `thm:connector-separator` / `thm:separator-proved` — the factorisation;
- `table:separator-skeletons` + `thm:sf0-projection` — the complete SF0 outer index, its containment
  audit, and the projection that solved its scale problem;
- Sol-C's `sf0-child-fixed-ports-v1` — the v2 refinement layer, with sealed coverage and fail-closed
  receipts.

**Every one of them applies only to `x >= 1`.** There are no such cells. None of it gates an open cell
any more.

The sequence is worth stating plainly, because it is the clearest lesson of the campaign so far. SF0
ran to completion on these four cells and could not decide them (§8.40). Sol-C measured the refinement
below SF0 and found `1,049,690,948` fixed-port children for *one* of 53 alive parents in the smallest
of them (`finding:sf0-child-multiplicity`) — and correctly returned `UNKNOWN` rather than weaken the
receipt discipline. **While that measurement was running, Pro killed all four cells by direct
enumeration.**

The architectural diagnosis is that the SF0-parent-then-refine decomposition **materializes before it
prunes**. Pro's enumerations prune structurally first — `beta` forced, capacity tightness, mandatory
boundary-loop incidences — and never materialize `1e9` objects. That lesson transfers to any future
layer built the same way, which is the reason both findings are retained rather than deleted.

### 8.42.7 Frontier

```
(1,3) j=1 x=0   4        (2,2) j=2 x=0   9        (3,1) j=3 x=0   4        total 17
```

**209 cells, 192 dead, 17 open.** Eighteen from Pro across eleven rounds, four from the compute
pipeline. Every survivor has `x = 0` and `j >= 1`; the work that remains is entirely multi-occurrence
kernel completion, with no long-connector factorization anywhere in it.

## 8.43 pro2 changes the coordinates, and three cells fall to two theorems: 17 -> 14  [L / V-orch mixed]

A different Pro instance was onboarded with a brief that deliberately presented the cell decomposition
as *a choice we made*, invited demolition of it, and asked for the single highest-value move rather
than the next cell. It declined to take a cell. What came back instead was a coordinate change, two
foundation repairs, and — as a by-product — three cells.

### 8.43.1 `beta <= s - 1` is proved, and our version of it was wrong at `s = 0`

`gap:beta-le-s-minus-1`, open since §8.41.5, closes in three lines.

The selected class/loop incidence graph `D` has 120 class vertices, `v` loop vertices, `120 + s` edges
(every class is covered, so `sum_C deg(C) = 120 + s` by the definition of class surplus) and `kappa`
components. Cycle rank is `E - V + kappa`, so

```
beta = (120+s) - (120+v) + kappa = s - v + kappa
```

giving the exact identity `s - beta = v - kappa = sum_H (v_H - 1)`, and per component
**`s_H - beta_H = v_H - 1`**. Then:

- `s = 0`: `-beta = v - kappa >= 0` and `beta >= 0` force **`beta = 0`**, and `v = kappa`;
- `s > 0`: some class has degree `>= 2`; `D` is **simple**, because a (class, marked-loop) pair
  supports at most one selected incidence, so that class joins two *distinct* loops in one component,
  giving some `v_H >= 2`, hence `v - kappa >= 1` and **`beta <= s - 1`**.

**Our statement was wrong at `s = 0`.** We had recorded `beta <= min(j, s-1)`, which at `s = 0`
evaluates to `-1` and admits no `beta` at all. Our *checker* happened to carry a `max(s-1, 0)` guard
and so tested the right thing, but 19 cells in the ledger have `s = 0` and sat under prose that did
not say what the code did. Nothing moves — `beta = 0` is what the guard already enforced — but the
rule now has a proof instead of a hope.

Verified here independently: the component identity holds on **87,344** connected kernels from our own
generator across loops 1–4, `beta` 0–2, deficiency 0–2, with zero violations, and both consequences
hold with zero violations on the same set.

### 8.43.2 The coordinate change, and what `x = 0` actually means

With `t_H` the number of maximal weight-2 blocks occupied by component `H`, `B = sum_H t_H`, and `w_b`
the metric weight at each boundary between consecutive maximal weight-2 blocks:

```
j     = beta + B - kappa = sum_H (beta_H + t_H - 1)
x     = sum_b (w_b - 3)                                  over EVERY block boundary
delta = l + sum_H (beta_H + t_H - 1) + sum_b (w_b - 3)
```

The middle line is the substantive one, obtained by matching `eta = eta_conn + eta_int + eta_rev`
against `B - kappa`: a same-component boundary contributes `w-2` to `eta_int` and `1` to `t_H - r_H`,
hence `w-3` to `x`, exactly as a cross-component boundary already does. Therefore

> **`x = 0` iff every maximal-block boundary has weight exactly 3.**

That is the precise semantic content of `x`, not the informal "number of long connectors". And since
every cell on the frontier has `x = 0`, the entire remaining problem is **one statement** —

```
every block boundary has weight 3   ==>   l + sum_H (beta_H + t_H - 1) >= 5
```

— rather than fourteen cells. It also explains structurally why the whole separator programme (§8.42.6)
went moot: at `x = 0` there is no long connector to place.

**Verified here on every object we possess**: the n=4 minimal 33, all eight n=5 minimal 153s across
both populated strata, Houston's 872, and our 873 — zero mismatches. The informative case is our 873,
which has `x = 6` with boundary weights `{3:18, 4:4, 5:1}`, and `4*1 + 1*2 = 6` exactly; Houston has
`x = 0` with all three boundaries at weight 3.

### 8.43.3 The block-packet theorem, which is the new load-bearing lemma

Call a component **good** when it is an incidence tree with every loop vertex full.

```
BP:    sum over good H of t_H  <=  4(1 + h + eta)
```

Proof in three steps: (1) skip-freeness and the one-boundary-cycle theorem give that `H`'s `t_H`
blocks come from cutting *one* proper boundary cycle at `t_H` distinct cut states, so `|Z_H| = t_H`;
(2) cut states from different blocks or components are distinct permutations, because the covering
path is simple; (3) each `Q`-orbit has exactly four states, so
`sum t_H = |union Z_H| <= 4|Omega|`. Combined with the established `|Omega| <= 1 + h + eta` — which is
*exactly* what our own `pro-reset` record already states — this gives BP.

It strictly strengthens `#{H good} <= 4(1+h+eta)`: the old estimate charged one cut state per
**component**, BP charges one per **block**. It also refines F1 to
`J_good <= 4(Delta + delta - 5)`, of which ordinary F1 is the case `J_good >= 0`.

**Verified here:** both ingredients are ours and both reproduce — exactly **180** `Q`-orbits of size
four, and the bidirectional four-full profile **(3,3,5,5,5,5)** on 720/720 states. BP itself holds on
every object we own, together with both distinctness steps, and Houston sits at **exact equality**
`sum t_H = 4 = 4(1+h+eta)`, so the bound is sharp.

**But the empirical test does not discriminate.** On every one of those objects `sum_H t_H = kappa` —
every good component occupies exactly one block — so BP degenerates to the old component-counting
bound and the regime where it is *strictly* stronger is never exercised. That is expected of
near-optimal objects, but it means the strengthening rests entirely on steps (1)–(3). **Tier `L`**
until an independent argument or a constructed split-component witness exercises it.

### 8.43.4 The `Delta = 1` exact-boundary layer is empty — two cells, uniformly

No first-occurrence-canonical path has `delta = 4`, `x = 0`, `Delta = 1`. Uniform in `l` **and**
`beta`; a layer, not a cell computation.

With `r = 6-l`: `x=0` gives `e = j = r-2` and `eta = r-2-beta`; `kappa = 4r+1+beta`; every bad
component consumes an omitted incidence or cycle rank so `h <= Delta+beta = 1+beta`, giving
`g >= 4r`; the phase bound gives `q <= 1+h+eta <= r`; **BP** then gives
`sum_{H good} t_H <= 4q <= 4r`, while every good component has a block so `sum t_H >= g >= 4r`.

Everything is equality: `h = 1+beta`, `q = r`, `g = 4r`, and **`J_good = 0`** — every good component in
exactly one block. *This is where BP is load-bearing:* `pro-reset` alone forces `g = 4r` but does not
force `J_good = 0`. All block excess is therefore bad, `T_bad = h + eta = r-1`, so removing bad blocks
leaves at most `r` runs of good blocks; the order-four port theorem caps a run at four components;
`4r` good components in at most `r` runs forces exactly `r` runs of exactly four, every bad block
internal and adjacent to a four-full run. The `(3,3,5,5,5,5)` wall then forces that boundary loop to
omit `>= 3` incidences against a budget of `Delta = 1`. Contradiction.

Every step reproduces here from our own tables, uniformly over all 15 `(l, beta)` combinations at
`delta = 4`, with the pinch `g >= 4r >= sum t_H >= g` exact.

**Scope, which we extended.** `Delta = 5l - s = 1` means `s = 5l - 1`, so the layer covers `l=1 s=4`,
`l=2 s=9` and `l=3 s=14` (`l=0` being dead by the reset theorem). pro2 claimed only `(3,1) s=4 j=3`
explicitly; the theorem as stated is uniform in `l`, and **`(2,2) s=9 j=2 x=0` was also open**, so this
closes **two** cells. `(1,3) s=14` was already dead.

### 8.43.5 `(3,1) s=3 j=3 x=0`, and a retraction that cost a cell

The `Delta = 2`, `l = 1` case needed a genuine computation. `kappa = 22+beta`, `eta = 3-beta`, and
`h <= Delta+beta` against `g = kappa-h <= 4(1+h+eta)` pinch to `h = beta+2` exactly, forcing `g = 20`
and `q <= 6` on every branch — all verified here. `beta=2` dies on block excess; `beta=1` dies locally
on 360 + 8,160 full rank-one kernels with **zero** one-block metric trails, so no outer cover is
consulted; `beta=0` splits into patterns A/B/C, and `351,200` overlays reduce to `39,300` packet keys
to `A:20, B:0, C:20`, the A and C survivors being the *same* twenty ownership keys.

**Replayed here in full from source, including the portion pro2 could not run.** 27/27 checksums,
verifier byte-identical; the `beta=1` catalogue regenerates identically (4.3 s); pattern C regenerates
identically across all 280 per-row records (1.6 s); and **pattern A** — which pro2 explicitly declined
to claim, its combined rerun having exceeded that session's timeout — regenerates identically across
all three shards, 56 orbits all ZERO, in ~32 s at six workers.

One release defect: nine source files hardcode the sandbox path `/mnt/data/superperm/boundary`, so the
shipped `--full-c` replay is **broken as distributed**. Portability, not mathematics, but it should be
re-cut before a third party tries it.

**And a caution worth preserving.** pro2 retracted its own first attempt at this layer
(`pro/theorems/SUPERSEDED_PHASE_PATH_ATTEMPT.md`) for implicitly linearizing the phase graph — a split
full component can itself change `Q`-phase, so its blocks need not be consecutive. The correct object
is a **phase cactus**: split full components contribute directed cycles among `Q`-orbits, bad-component
runs contribute bridges, and the route is an Euler trail through it. The retraction **cost a cell**:
the superseded draft claimed both `(3,1) s=3 j=3` *and* `(2,2) s=8 j=2` "uniformly over every
cycle-rank branch"; the corrected argument claims only the first. Self-caught, which is the good news.
The bad news is that BP, the `Delta=1` proof and this all live in the same region.

### 8.43.6 Frontier

```
(1,3) j=1 x=0   4        (2,2) j=2 x=0   8        (3,1) j=3 x=0   2        total 14
```

**209 cells, 195 dead, 14 open.** The `Delta = 1` layer is gone entirely and `Delta = 2` is gone at
`l = 1`; what remains is `(2,2)` at `s = 1..8`, `(3,1)` at `s = 1,2`, and the four `(1,3)` cells Sol-B
is working. Two of the three kills rest on `lemma:block-packet`, which is `L`, so the honest reading is
that **the frontier is 14 with a lemma to discharge, not 14 outright.**

## 8.44 pro1 walks the `(2,2)` column down, and the two threads meet on one cell: 14 -> 9  [L]

Six cells in six rounds — `(2,2) j=2 x=0` at `s = 9, 8, 7, 6, 5, 4` — while pro2 was working the
coordinate change. Five are new here; `s = 9` was **already dead**, and that overlap is the most
interesting thing in the round.

### 8.44.1 The shared shape

Two-/three-hole or F2 kills `beta = 1, 2`. At `beta = 0`, `B - kappa = 2` leaves exactly two
multiplicity forms. **One component in three blocks dies on endpoint-safe capacity before any port is
chosen** — every one of these six cells. **Two components in two blocks each** is ground out over the
three chronological words `HHKK`, `HKHK`, `HKKH`, with `full/full`, `full/deficient` and
`deficient/full` branches; the latter two use *transfer-free relaxations* — arbitrary physical exits,
retaining only mandatory starts, loop ownership and the omission budget — so a zero is conclusive.

Reversal does real work. With `rho(p) = reverse(p)` and `phi(p) = shift(rho(p))`, reversal is an
**anti-isometry** (`wt(p,q) = wt(rho q, rho p)`) preserving components, cycle rank, loop degrees,
fullness and one-hole deficiency — verified on all `720^2 = 518,400` ordered pairs and 720 incidence
flags. It maps the `HHKK` and `HKHK` `deficient/full` branches onto already-empty `full/deficient`
ones, leaving only the self-reversing `HKKH` to check directly. That is a genuine halving, not a
convenience.

### 8.44.2 Scale

```
s=8   390,372,480 K-port trials
s=7   1,148,964,480 across 84 shards, plus a 44,064,000-orientation HKKH branch
s=6   one-hole/one-hole needed exact incidence-forest completion:
      1,554,064 rich states, 841,756,088 root pairs, 1,757,566,330 nodes, 0 completions
s=5   15,811,200 full/full tests plus 74,905,496 forest nodes at (1,1)
s=4   50,700 layouts at (0,0); 86,778,762 nodes leaving 1,950 support-free candidates,
      then 11,331,360 exact orientations; 2,003,097,600 orientations in deficiency-1 HKKH;
      72,228,727-node forest completion
```

### 8.44.3 What we verified, and what we did not

**Every scalar and capacity claim in all six kills reproduces from our own tables**: `kappa =
24-4l+Delta = 17,18,19,20,21,22` at `s = 9..4`; the `s=9` pair `4+3+3+3 = 13` and `3+3+3+3 = 12`
against 16; `s=8`'s `S(2)+3S(0) = 16` against 17 and `5*S(0) = 15` against 16; `s=7`'s
`S(2)+S(1)+2S(0) = 17` against 18; `F_3(4) = 18` against 20; `F_3(5) = 18` against 21 and
`F_4(3) = 19` against 20; `F_3(6) = 21` against 22; and `s=6`'s `v - kappa = 6` non-root loops.

**None of the six archives has been downloaded.** No checksum is bound and no enumeration is replayed.
The billions of port trials and the forest completions are the load-bearing content and they are on
report only. Tier `L`.

### 8.44.4 A completeness audit that caught itself

Worth recording because it is the failure mode this campaign fears most. While packaging `s=5`, pro1's
own audit **found two uncovered shard intervals** — `case 394: 270..315` and `case 395: 180..225` —
ran them, got zero, and then hardened the verifier to reconstruct the union of all shard intervals and
**refuse the certificate** unless every one of the 1,400 cases covers `0..720`.

Self-caught, and the fix is structural rather than a patch. It is also a reminder that these are large
sharded computations in which coverage gaps are possible — which is the argument for obtaining the
archives rather than trusting the summaries.

### 8.44.5 The two threads meet, and it is BP's only external check

`(2,2) s=9 j=2 x=0` is `Delta = 1`, so it lies in pro2's exact-boundary layer (§8.43.4) — a theorem
uniform in `l` that rests on `lemma:block-packet`. pro1 killed the same cell independently, **without
ever invoking BP**, by the direct capacity argument above.

That does not prove BP. But it is a successful prediction of a BP-dependent theorem at the one point
where the two threads overlap, and — since no object we own exercises BP's strictly-stronger regime
(§8.43.3) — **it is the only external check BP has.**

### 8.44.6 Frontier, reconciled across threads

Neither thread's running total is right on its own. pro1 says 11, not knowing pro2 killed `(3,1) j=3`
at `s=3` and `s=4`; pro2's view says 14, not knowing pro1 killed `(2,2) s=8..4`. The union:

```
(1,3) j=1 x=0   s=1,2,3,4      (2,2) j=2 x=0   s=1,2,3      (3,1) j=3 x=0   s=1,2
```

**209 cells, 200 dead, 9 open.** Every survivor has `s <= 4` except the three `(2,2)` cells at
`s <= 3`, and the whole frontier now sits in the low-`s`, high-`Delta` corner. Four of the nine are
Sol-B's `(1,3)` column; the other five have never been directly attacked at these `s` values.

## 8.45 The endgame: 9 -> 2, three threads, and one bookkeeping failure of our own  [mixed]

Everything since §8.44, compressed. Seven cells fell in roughly a day, `(2,2)` and `(3,1)` were both
eliminated entirely, and the frontier is now **two cells in one column**.

### 8.45.1 The kills, in order

| cell | thread | scope | the argument in one line |
|---|---|---|---|
| `(2,2) s=1 j=2` | pro1 | **metric** | `M(19) = 25 < 27` forces `T` anomalous; both multiplicity forms enumerated to zero |
| `(2,2) s=2 j=2` | pro1 | canonical | `M(18) = 24 < 26`, `F_3(7) = 21 < 24`; 579 receipted jobs, `visible = 0` in every one |
| `(3,1) s=1 j=3` | pro1 | **metric** | `M(19) = 25 < 27`; four shapes `T^4, T^3S^2, T^2S^3, T^2S^2K^2` to zero |
| `(3,1) s=2 j=3` | pro2 | canonical | **by theorem** — the one-hole phase tax, §8.45.2 |
| `(1,3) s=1 j=1` | pro1 | **metric** | dies at the *class* level: 368 complement lookups, zero hits |
| `(1,3) s=2 j=1` | pro1 | canonical | `M(18) = 24 < 26`; 30,462 three-loop + 1,060 two-loop records to zero |
| all `beta=1` at `(1,3) s=2,3,4` | Sol-B | canonical | 166,920 rank-one kernels, zero metric one-path covers |

Every scalar claim in every one of these reproduces here from `table:M` and the confinement
identities. The releases are a different matter — see §8.45.5.

### 8.45.2 `F1++`, the one-hole phase tax

pro2 closed `(3,1) s=2 j=3` with a theorem rather than the planned Job A/B/C sweeps. Let `m_1` count
internal bad runs consisting of a single proper one-block component of total deficiency one, and let
`chi = J_good + R_int - (q-1)` be the phase slack. Then

```
m_1 <= chi        hence   q <= 1 + h + eta - m_1
                  hence   sum_{H good} t_H <= 4(1 + h + eta - m_1)          (BP+)
                  hence   20 + J_good + 4 m_1 <= 4(Delta + delta)           (F1++)
```

At `delta = 4` that reads `J_good + 4 m_1 <= 4(Delta - 1)`, so at `Delta = 3` it is `<= 8`: the
`J_good = 2` branch needs `10 <= 8` and `J_good = 3` needs `15 <= 8`. Both dead by arithmetic.

`J_good = 0` dies separately and prettily. The split one-hole component forces `O(u) = I(v)` across
it, hence `v = Q(u)` by the full-loop port theorem, hence `Q^L(v) = v` where `L` is the length of the
good run between them — so `4 | L`, against run lengths 2 and 3.

pro2's own framing is the part worth keeping: **internal proper one-hole blocks consume phase-cycle
capacity rather than helping connect packets.** That is a non-scalar correction of exactly the kind
the general exact-boundary theorem was missing.

### 8.45.3 `l = 3` properness is FALSE — a clean negative

We asked pro2 whether its `l = 1` properness theorem extends to `l = 3`, since that would make the
entire `a(6) = 872` result metric rather than canonical. **It does not,** on two independent grounds:

- At `l = 1` the entered-loop excess is a mass-5 circulation, and `Gamma` has no cycles of length 1 or
  2, so it is a single directed 5-cycle — forcing `d(C) in {0,1}` and `k_C <= mu(C) <= 2`, below the
  three selected generators in one rotation class an improper transition requires. At `l = 3` the
  circulation has mass 15 and **realizable orbits attain `d(C) = 2`, hence `mu(C) = 3`.** The bound
  fails on realizable orbits from our own `table:mass15`, not on hypothetical ones.
- Local improper records genuinely exist: pro1's complete one-hole two-block catalogue has
  **40 / 1,640 / 44,080** skip-using two-path covers at 3 / 4 / 5 loops.

So the remaining cells close as **canonical** kills, which `scope:canonical-suffices` licenses. The
replacement strategy pro2 proposed is better targeted than the theorem we asked for: *localize every
improper transition to the unique `j = 1` anomaly, then eliminate that anomaly with the complete
metric catalogue.*

Recorded as `finding:l3-properness-false`, `V-orch`, with `src/verify_l3_s3_reduction.py`.

### 8.45.4 Where the last two cells stand

```
(1,3) j=1 x=0     s = 3   and   s = 4
```

**`s = 3`** (pro2) is six sectors from done. `beta = 1` is closed *metrically* —
`F_2(11) = M(7) + M(4) = 23 < 24` forces the cyclic component full, and the full rank-one one-block
catalogue is empty. At `beta = 0`, `M(17) = 24 < 25` forces **every survivor to contain an improper
transition**, so the split component is deficient with `|L_A| in {3,4}`; `F_3(7) = 21 < 23` caps
`d_A <= 4`; and `d_A = 1` dies on a collapse to `F_2(11) = 23`, which is attained at **exactly** the
budget splits `(4,7)` and `(7,4)` — that uniqueness is what makes the two-chain tie certificate
decisive rather than suggestive. Remaining: `(|L_A|, d_A) in {3,4} x {2,3,4}`.

**`s = 4`** (pro1, with Sol-B in parallel) has `beta = 1` already closed by Sol-B, and at `beta = 0`:
`M(16) = 22 < 24` forces the split multi-loop, and `F_3(7) = 21 < 22` caps `d <= 3` — **four**
deficiency strata, fewer than any cell yet closed in this column.

### 8.45.5 A bookkeeping failure, ours

At one point the ledger read **8 open while we were reporting 3**. Four verified kills — `(2,2) s=1`,
`(2,2) s=2`, `(3,1) s=1 j=3` and `(3,1) s=2 j=3` — had been checked, reported, and **never written to
the ledger**. The standing rule is to record as part of processing a result; we went straight from
verifying to writing briefs and skipped it four times.

It was caught by `src/verify_d4_priced.py`'s ownership-map check, which is exactly what that checker
is for — the same mechanism that caught the stale `d4-l2j1-column` entry in §8.38.4. **The check has
now caught drift three times.** Its value is not the count; it is that a wrong count cannot survive
contact with it.

Also worth recording plainly: **20 of the 207 dead cells still rest on releases nobody has replayed.**
Fifteen archives are staged at `incoming/releases/`, hash-verified against their published values, and
two more (`l3_s1_complete_release`, `l3_s2_complete_release_v2`) are not yet downloaded. Until those
are replayed, `a(6) = 872` — once the last two cells fall — sits at tier `L` on replay debt rather than
on mathematics.

### 8.45.6 Three self-caught defects in the other threads, for the record

The standard the campaign has converged on is worth stating, because all three were found and fixed by
the thread that made them:

1. **pro1, `(2,2) s=1`:** the fast helper's `HKKH` branch was a **no-op**; every receipt from that
   implementation was retracted and the branch reimplemented explicitly in both colour orientations.
2. **pro1, `(3,1) s=1 j=3`:** the clean-chain catalogue inherited from the earlier `j=2` work **omitted
   13 valid categories**. Every provisional zero was discarded and the `B <= 4` universe rebuilt from
   first principles — 125 categories, 2,141 records, byte identity enforced.
3. **pro1, `(1,3) s=2`:** one of four `d=0` three-loop shard logs had been **overwritten by an
   interrupted replay**. The missing interval was identified as exactly kernels `910..1819`, replayed
   independently, and the four disjoint shards shown to reproduce the frozen aggregate.

Two of the three are *inherited-artifact* defects — a catalogue or log carried forward from earlier
work that was silently short. That is the failure mode to keep watching, and it is why any catalogue
reused into `(1,3)` needs re-deriving: `Delta` reaches 12 there, and anything built for `Delta <= 9`
is short by construction.

### 8.45.7 Frontier

```
(1,3) j=1 x=0    s = 3, 4        total 2
```

**209 cells, 207 dead, 2 open.** Nineteen from pro1, three from pro2, four from the compute pipeline,
and the rest from the filters and columns of chapters 8.22–8.44.

## 8.46 `(1,3) s=4` falls, and the retracted inference is not reused: 2 -> 1  [L]

pro1 closed `(1,3) s=4 j=1 x=0`. **209 cells, 208 dead, one open.** The whole of `a(6) = 872` is now
the single cell `(1,3) s=3 j=1 x=0`.

The mathematical content is thin — the interest is in what the argument *declines* to use.

### 8.46.1 The coordinates, and where the sixteen come from

```
v = 27,   Delta = 5l - s = 11,   kappa = v - s = 23,   B = kappa + j = 24,   B - kappa = 1
sum_H (v_H - 1) = s - beta = 4
```

So exactly one component `A` is split into two chronological blocks. Two facts bound it, and **both
are pure capacity**:

- **`|L_A| >= 2`.** If the split were a singleton, every component would be an interval macro and the
  24 blocks would form one exact chain of exposed budget `Delta + 5(B - kappa) = 16`, against
  `M(16) = 22 < 24`. Together with `|L_A| <= s + 1 = 5` this gives `|L_A| in {2,3,4,5}`.
- **`d_A <= 3`.** Removing `A` leaves 22 clean components in three exact weight-3 chains. The ladder
  is exact at the boundary:

```
 d_A     clean budget   F_3     vs 22
  0          11          27      live
  1          10          27      live
  2           9          24      live
  3           8          24      live     <- last survivor
  4           7          21      DEAD
  5           6          21      DEAD
```

Hence `4 x 4 = 16` parameter combinations, and pro1 enumerated all sixteen: layouts
`[909, 438, 171, 45]`, five-loop port catalogues of `1,839,000 / 3,245,404 / 3,728,348 / 3,487,814`
records at `d = 0..3`, seven disjoint parent-index shards, zero residuals throughout.

### 8.46.2 The step that is *not* taken

This is the point of the section. At `s = 3` we wrote — and relayed to Sol-B, generalised to `s = 4` —
that `M(budget) < B` forces an **improper transition**, hence a deficient `A`, hence `|L_A| >= 3`,
collapsing sixteen combinations to nine. **That inference is false** (§8.45.4, `finding:s4-nine-sector-
refuted`). `M(budget) < B` excludes only the configuration in which *every* block is an interval macro;
cutting a skip-free full tree's proper ribbon cycle into two chronological blocks supplies the
non-macro by itself. Sol-B froze the witness: a full two-loop tree, `beta = 0`, deficiency 0, 9 classes,
10 incidences, **zero** selected improper targets, whose proper 10-arc cycle splits `6 + 4` with cut
states `651234` and `134652` in different `P`-orbits.

pro1's `s = 4` kill uses the corrected sixteen-combination envelope. `d_A = 0` and `|L_A| = 2` — the
two branches the bad inference would have discarded — are enumerated. `src/verify_l3_s4.py` checks the
`|L_A| >= 2` step and then explicitly records that the improper-transition conclusion is **not** drawn,
because the previous version of this mistake survived by being written into a checker's *message text*
rather than its condition, so the checker passed while asserting something false.

### 8.46.3 Three threads, seven shapes

The clean side carries surplus `4 - (|L_A| - 1)`, distributed over multi-loop clean components. The
abstract shapes are the partitions of that residue:

```
(|L_A|, clean partition) =  (2,[3])  (2,[2,1])  (2,[1,1,1])  (3,[2])  (3,[1,1])  (4,[1])  (5,[])
```

**Seven.** pro1 reports seven, Sol-B counted seven independently while re-overlaying its 456/108/84
work, and `src/verify_l3_s4.py` re-derives them here from the partition arithmetic. Three threads, one
number, arrived at separately — which is the evidence standard the campaign is aiming for and rarely
gets on a structural claim.

### 8.46.4 A fourth self-caught defect, and it is the dangerous direction

pro1's first deficiency-two run used an **incorrect remaining-deficiency prune and under-generated**.
Under-generation is the unsound direction for a zero: a search that misses candidates reports emptiness
it has not earned. It discarded every output from that run rather than patching it, and included only
the corrected seven-shard census.

That makes four self-caught defects from this thread (§8.45.6), and **three of the four are the same
species** — a catalogue, log or prune that silently narrows the universe. Add `defect:d4-l3-highs-
unsound` (1,840 omitted one-hole port tuples), the 13 omitted categories at `(3,1) s=1 j=3`, and our
own `confinement_cells(delta)` defaulting to `drop_l0=True` — which made us quote the delta=5 census as
`190 -> 15 -> 5` when the full universe runs `196 -> 21 -> 6 -> 5` — and the pattern is unmistakable.
**A silently narrowed universe is this campaign's characteristic failure**, it has appeared in every
thread including ours, and it is invisible to any checker that tests the conclusion instead of the
scope.

### 8.46.5 Frontier

```
(1,3) s=3 j=1 x=0        total 1
```

**209 cells, 208 dead, 1 open.** The one open cell has both Pro instances on it, deliberately: pro2 by
phase and packet structure, pro1 by catalogues and complementary class masks. Two independent closures
of the last cell are worth more than one.

What that does **not** buy is the certificate. `rung:872` stays at tier `sketch` and would still be
short with the cell closed: an outside replay signed 16 of 20 cells and **withheld four**, three of
them purely because release archives — `49a603a4`, `bcd08f01`, `68161b17`, and now `281ecff6` — were
never downloaded. Its own sentence is that `a(6) = 872` is not yet independently checkable, and that
three of the four gaps close by fetching files whose hashes we already hold.

### 8.46.6 The four missing archives, obtained and bound

The three archives that had blocked an outside replay from signing `(1,3) s=1`, `(1,3) s=2` and
`(2,2) s=1` — plus `l3_s4` itself — are now staged at `incoming/releases/`.

```
l3_s1_complete_release          49a603a4…   OK
l3_s2_complete_release_v2       bcd08f01…   OK
s1_j2_x0_complete_release_v2    68161b17…   OK      (the recut manifest)
l3_s4_complete_release          281ecff6…   OK
```

Every outer hash matches the value its author published, every member name is traversal-safe, and
**all four shipped verifiers pass here**. Their output reproduces the ledger digit for digit — `l3_s1`
returns 968 kernels, 609,987 kernel/layout cases, 84 chain specifications, 112,922 raw templates,
63,782 distinct external records and **0** class-complement matches; `l3_s4` returns 16 branches,
layouts `[909, 438, 171, 45]`, and the `L5` catalogues `1,839,000 / 3,245,404 / 3,728,348 / 3,487,814`
that §8.46.1 quotes. `SHA256SUMS.txt` now verifies clean across **twenty** archives, and
`src/verify_release_archives.py` re-runs the whole thing from the staged zips.

**Be precise about what this is worth.** Each `verify_release.py` is the *author's own code checking
the author's own frozen logs and binaries*. A pass proves a checksum bound and internal consistency —
not that the enumeration is correct. Nothing here regenerates a catalogue with our primitives. So the
four dependent cell rows move `L` → `receipts` and stop there; `V-orch` would require a replay we have
not done.

**And a fifth portability defect.** `l3_s1_search.cpp` includes `<bits/stdc++.h>`, which is
libstdc++-only and absent under Apple libc++, so that release does not build out of the box. It joins
the hardcoded `/mnt/data` path in `six_hole_j1_d1_probe.py`, the absolute-path `CHECKSUMS` in pro2's
*"portable"* `delta2_l1` recut, and the `.pyc` mismatch in `s1_j2`. We shim the header on
`CPLUS_INCLUDE_PATH` rather than patch the source, so the unmodified verifier is what runs — but the
pattern is now consistent enough to state as a rule. **A release that builds only on its author's
machine is not a release**, and every one of these was invisible to the shipped checker that was
supposed to catch exactly this.

## 8.47 `(1,3) s=3` falls. **`a(6) = 872`.**  [L]

The last cell is empty.

```
(e, l, s, Delta, j, x) = (1, 3, 3, 12, 1, 0)   is canonical-UNSAT

209 cells, 209 dead.        a(6) = 872.
```

### 8.47.1 What was actually eliminated

The `beta = 1` branch was **not** recomputed — it is independently closed twice
(§8.45.4, `finding:l3-beta1-closed`). What this certificate kills is the whole `beta = 0` envelope,
in its **corrected** form:

```
|L_A| in {2, 3, 4}      x      Delta_A in {0, 1, 2, 3, 4}      =   15 branches
```

and that is the substance of it. The withdrawn six-sector reduction (§8.46.2) would have enumerated
`{3,4} x {2,3,4}`. This certificate covers, explicitly, every branch that reduction had wrongly thrown
away:

- **full split components**, `Delta_A = 0`;
- **two-loop** split components;
- **proper ribbon-cycle splits whose two chronological pieces are not separate interval macros** —
  precisely Sol-B's frozen refuting witness;
- every **metric** improper-transition realization;
- every distribution of the remaining local surplus over the clean components.

The error we made cost a round. It did not cost the result, because the fix was to enlarge the
envelope and enumerate it, not to find a better theorem.

### 8.47.2 The ledger

`v = 27`, `kappa = 24`, `B = 25`, `B - kappa = 1`: exactly one multi-loop incidence-tree component `A`
in two blocks, leaving **23** clean components in three exact weight-three chains.

| split `A` | `Delta_A` | port records |
|---|---|---:|
| 2 loops | `0..4` | 968 |
| 3 loops | `0..4` | 27,546 |
| 4 loops | `0..4` | 677,430 |
| **total** | **15 branches** | **705,944** |

Exact three-region layout counts at `Delta_A = 0..4`: **`1164, 585, 240, 75, 18`**.

```
705,944       anomalous physical-port records
250,666,902   kernel/layout configurations
2,795         class/loop-disjoint side pairs
0             complete residuals — in every one of the 15 branches
```

Every side pair sits at `Delta_A <= 1`; deficiency two and above are empty before the disjointness
stage is even reached. And at `|L_A| = 4` the split component consumes all three units of local
surplus, so **every clean component is a singleton loop** and `A`'s exact class-mask complement is
imposed — the `s = 1` technique reappearing at the top of the envelope.

### 8.47.3 Why this is stronger than a single-thread receipt

We check three things, and the third is the one that matters.

1. **Every scalar**, recomputed here from `table:M` — `kappa`, `B`, the surplus identity,
   `M(17) = 24 < 25` forcing `|L_A| >= 2`, and the capacity ladder whose boundary is exact:
   `F_3(8) = 24 >= 23` keeps `Delta_A = 4` alive, `F_3(7) = 21 < 23` kills 5.
2. **The frozen ledger's internal arithmetic** — all 15 `records x layout = configurations` products,
   and the three column totals.
3. **The input catalogues, against three archives we independently hold and have hash-verified.**

```
two-loop     135 / 224 / 242 / 212 / 155        IS  l3_s1's catalogue
three-loop   27,546  +  s=2's d=5 value 2,916   =   30,462  =  l3_s2's U2 total
four-loop    85,500 / 148,376 / 167,494 / 153,688   ARE  l3_s4's L4_d0..d3
```

Only the four-loop `d = 4` catalogue — 122,372 records, built through 379 memory-safe generation
shards — is new. **Three previously hash-bound releases corroborate the inputs of the final one.**

The release itself is staged, `cd6123ae…` matches the published hash, and its own verifier passes here
reproducing all of the above. Its internal audit is the most thorough of the campaign: **two complete
executions under different shardings** (1,658 frozen shards against 1,419 replay jobs), all **154**
shards that reached a nonzero class-disjoint side pair replayed exactly, an independent clean-chain
implementation reproducing the layout counts, and 422 internal checksums passing on a fresh
extraction.

### 8.47.4 The honest tier

`ledger.py` takes the **weakest** tier over the dependency closure, and it computes **`L`** for
`rung:872`. That is the number to quote. Eleven `delta = 4` cell rows are single-thread receipts with
our own scalar re-derivation but no replayed enumeration, and a shipped `verify_release.py` is the
author's own code checking the author's own frozen logs.

What would raise it, in order of value:

1. **`(2,2) s=3 j=2`** — the one cell an outside replay withheld for a real reason: its deep searches
   replay only against frozen state databases whose source tables are absent.
2. **`(3,1) s=2 j=3`** — its `beta = 1` result was an unreproducible scratch run.
3. Independent replay of the eleven `L`-tier enumerations.

All **21** release archives are now staged and hash-bound at `incoming/releases/`, and every shipped
verifier passes. **The mathematics is complete; the certificate is not.**

```
867 <= a(6) <= 872        the published range
a(6) = 872                proved here, at tier L, pending the replay work above
```

### 8.47.5 The round-2 adversarial audit: the cell holds, four of our claims do not

An independent red team attacked the closed proof. **The final archive survived.**

```
422 archive checksums                                        pass
705,944 records, SEMANTIC validation (not just checksums)    pass
independent catalogue counts, every sector                   match, incl. the new 122,372
154 load-bearing shards replayed                             2,795 side pairs, 0 residuals
fresh full replay, 1,419 jobs, 319.83 s                      0 residuals
separate CLEAN-ROOM engine, hardest sector (4-loop, d=4)     0
```

It hunted specifically for the failure modes this campaign has actually suffered — a hidden
proper-only restriction, a forced nonempty region, a missing forest shape, a `W4` seam, an unsafe
normalization — and **found none**. It confirms the envelope is all 15 combinations. Its verdict: it
signs the final canonical cell closure, but **not** a referee-grade global `a(6) = 872` certificate.

**Four corrections to us, all accepted.**

1. **The `(1,3) s=1` all-object label is withdrawn.** The canonical zero is signed after a fresh full
   source execution. The stronger metric claim is not: the repeated-component reduction invokes the
   skip-free one-block lemma whose established safe form is `H2'`, which is canonical-only. Nothing
   downstream moves — `scope:canonical-suffices` already bridges it and `rung:872`'s scope was already
   canonical-only.
2. **Our "the cell is signed" on `(3,1) s=2 j=3` was too strong**, recorded the same day. `beta = 1`
   is signed and reproducible; the whole cell is not, because its `beta = 0`, `h = 3`, `J_good = 1`
   kill is a claimed sweep of 182,460 overlays with no archived source, receipt, or second replay.
   No omitted branch and no counterexample — an evidence gap, not a mathematical one.
3. **Stale prose said `|L_A| <= 3`.** The correct bound is **four** — the split component alone can
   carry all three surplus units — and the archive does cover it.
4. **A third false counter.** Published `T2_d5 = 96` is really 92 two-loop records plus the four
   one-loop `S2_d0` records. We reproduced this from arithmetic alone: the archive's own `T2_records`
   total of 1,060 forces `968 + 92`, not `968 + 96`. The downstream search used the 96-record
   *superset*, so its zero survives. It joins the `s4` loader and the `s5` double-count.

### 8.47.6 The finding that matters most is about our own tooling

`src/ledger.py`'s validator **accepted four semantically destructive mutations**, all returning
`0 problems`:

```
mark a counted cell class OPEN                                    accepted
redistribute cell counts between rows                             accepted
retag EVERY canonical-only kill as all-object                     accepted
DELETE scope:canonical-suffices from rung:871's dependencies      accepted
```

The last is the sharpest: that edge is the *only* thing licensing canonical-only kills to yield an
all-object bound, and deleting it changed nothing. The validator was checking schema, dependency
existence and scalar totals — **not partition meaning and not the induction**.

Two are now fixed: a rung may not rest on an open cell class at the level it claims to close, nor on
canonical-only kills without `scope:canonical-suffices` in its closure. Both mutations now fail.

**Two are not, and are recorded as open rather than papered over.** Count redistribution is caught at
`delta = 4` by `verify_d4_priced.py`'s ownership map and nowhere else; blanket retagging is not
structurally detectable from the ledger at all.

There is a second-order lesson here. The audit's reproducer passes *when we are broken* — its success
condition is "all four accepted." Fixing two made it exit nonzero, and the tempting move was to drop
it from the checker chain. That would have been this campaign's characteristic failure exactly:
a silently narrowed universe. `src/verify_redteam_r2.py` instead runs it and asserts the inverted,
per-mutation truth, so the two open holes stay visible and any regression on the two closed ones
fails.
