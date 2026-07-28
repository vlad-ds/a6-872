# Adversarial audit of the candidate bound `a(7) >= 5896`

Date: 2026-07-28  
Dispatch: `BRIEF_SOL_D_A7_VERIFY.md` from `sol_d_dispatch.zip`  
Audit status: complete; claim remains quarantined

## Executive verdict

I did not find a mathematical counterexample to the candidate bound. The
strongest bound surviving this audit is still

> **`a(7) >= 5896`**

The exact theorem wording supported by the combined bundle and audit is:

> **Conditional on the a6-872 package's stated n-uniform
> first-occurrence/defect/confinement reduction, one-block interval-macro and
> master-capacity theorems, canonical-scope induction hypotheses, and the prior
> all-object rung stipulated by the dispatch, the audited n=7 computations
> exclude every level `delta=0..11`; therefore `a(7) >= 5896`.**

The conclusion needs three separate evidence labels:

1. **As a finite computation, including the new audit receipts: CONFIRMED.**
   Independent programs reproduce the exact-chain capacities, the decisive
   `M_7(21)=41` seam zero and witness, all required n=7 port premises, the
   partition bound `W(66)=130`, every defect level `delta=0..11`, and the
   `62 -> 14 -> 0` refinement.
2. **As mathematics under the a(6) package's theorem statements: CONDITIONAL
   IMPLICATION CONFIRMED.** Given the imported theorem layer and prior rung, the
   n-uniformity audit finds no missing n=7 premise. The two new structural
   steps, blockwise intervalization and the full-endpoint tax, survive
   adversarial analysis. This does not re-establish the whole inherited a(6)
   package unconditionally.
3. **At referee grade: NOT YET.** The delivered claim bundle omits same-standard
   receipts for `delta=9,10`; its load-bearing Python checks disappear under
   optimized execution; its replay does not pin or guard the Python version;
   and three prose/numerical statements require correction. The audit package
   repairs the missing computation but does not silently rewrite the source
   bundle.

This is therefore a positive verification result with a release hold, not an
announcement recommendation.

## Task verdicts

| Task | Verdict | Result |
|---|---|---|
| 0. Presentation gap | **GAP in delivered bundle; CONFIRMED by audit repair** | Both shipped global verifiers enumerate only `delta=11`. The new independent receipt kills `delta=9` and `10` by the ordinary master-capacity bound, with margins 16 and 5. |
| 1. Capacity table and seams | **CONFIRMED** | The full table survives; join necessity and deduplication are sound; all required allocations are present; the 41-macro witness is valid. One aggregate pair count in the prose is wrong but harmless. |
| 2. n=7 port premises | **CONFIRMED** | All requested facts hold over 5,040 states; the same implementation reproduces the n=6 calibration. |
| 3. `r`, `D`, and `W` | **CONFIRMED with wording GAP** | Recurrence direction is sound and `W(66)=130`. The evidence proves `r(42) >= 22`, not the asserted equality `r(42)=22`; the weaker statement is exactly what the proof needs. |
| 4. Levels and new refinements | **CONFIRMED with one stronger-direction REFUTATION** | Every level `0..11` closes. Pattern 1 does not break the stated domination. The endpoint tax is sound. The dispatch's claimed minimum margin 1 is false; the current bound gives a larger margin. |
| 5. Imported theorem layer | **CONFIRMED under stated imports** | Uniform arguments are genuinely uniform; all finite n=7 ingredients consumed by `pro-L2` and `pro-L3` were exhaustively checked. |
| 6. Replay and hygiene | **Computation CONFIRMED; hygiene GAP** | Full one-command replay completed under Python 3.12.12. Reproducibility and verifier-hardening defects prevent referee-grade status. |

The detailed workstream reports are:

- `audit_agents/capacity/findings.md`
- `audit_agents/premises_dp/findings.md`
- `audit_agents/delta_refinement/findings.md`
- `audit_agents/hygiene/findings.md`

## Input and reference integrity

The supplied archive has SHA-256
`b1e904cd10fa067631f1dcf3a334b49937a4461c0db19d2adda2c708b9bb56c5`.
It contains 34 members, has no unsafe path or symlink member, and passes CRC
testing. All 30 entries in the claim bundle's `SHA256SUMS.txt` pass; the
manifest itself is the only unlisted file
(`audit_agents/hygiene/findings.md:7-10` and
`audit_agents/hygiene/hygiene_audit.expected.json`).

The a(6) reference repository was read at clean commit
`d3d64bc0bd999b82cdf04668714b38099419e953`. Exact source hashes and the tested
runtime/compiler versions are recorded in `SOURCE_METADATA.json`.

The source bundle and reference tree were not edited. Every audit artifact was
created under the separate audit tree.

## Task 0: the missing `delta=9,10` receipts

The delivered bundle fails the dispatch's strict presentation test. Both
`verify_a7_5896.py` and `crosscheck_a7_5896.py` are fixed to level 11, while
the proof note refers to an earlier 5895 calculation that is not included
(`audit_agents/delta_refinement/findings.md:27-44`).

The independent repair enumerates the intentionally over-generated universes
from the formulas, without importing bundle code:

| level | branches | master survivors | minimum kill margin |
|---:|---:|---:|---:|
| 9 | 3,190 | 0 | 16 |
| 10 | 4,576 | 0 | 5 |

Both levels are killed by partition closure `W`, max-plus convolution, and the
ordinary master-capacity inequality. Neither the new blockwise refinement nor
the endpoint tax is needed (`audit_agents/delta_refinement/findings.md:39-50`;
machine receipt:
`audit_agents/delta_refinement/independent_delta_audit.expected.json`).

Consequently:

- the original bundle alone does not self-contain the 5896 computation;
- this audit package supplies the missing same-standard receipt;
- after that repair, the strongest audited bound remains 5896 rather than
  falling to 5893.

## Task 1: exact-chain capacities and seam necessity

The audited table is

```text
M_7(0..21) =
5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,40,41.
```

A definition-only enumerator reproduces:

- `M_6(0..5) = 4,4,7,7,10,10`;
- `M_7(0..10) = 5,5,9,9,13,13,16,16,20,20,24`;
- `M_7(11)=24`.

The clean-room memoized `G=12` attempt exceeded 10 GB and was stopped; this is
explicitly preserved as a negative compute receipt. A fresh compilation of the
bundle's unpruned C++ source visited 130,005,865 nodes and returned 27. This
source rebuild is not mislabelled as a second clean-room implementation
(`audit_agents/capacity/findings.md:67-81`).

For every `G=11..20`, a fixed split of a hypothetical chain is sufficient.
All integer half-budget allocations consistent with the direct `G<=10`
lower bounds occur in the 48-job seam list; none are missing. Endpoint
relabeling transports the exact ports and selected supports equivariantly, and
the only remaining cross-seam condition is support-mask disjointness. Thus
deduplicating by normalized support mask does not merge a join-relevant field,
and every forbidden chain would produce a checked hit
(`audit_agents/capacity/findings.md:83-149`).

For `G=21`, a hypothetical 42-chain splits as `21+21`. Because
`M_7(9)=20`, each half costs at least 10, so the only allocations are
`(10,10)`, `(10,11)`, and `(11,10)`. A separate seam implementation obtains:

| half cost | nodes | leaves | normalized masks | raw masks |
|---:|---:|---:|---:|---:|
| 10 | 10,465,849 | 264 | 264 | 44 |
| 11 | 36,954,139 | 3,816 | 3,204 | 534 |

The three joins check `11,616 + 140,976 + 140,976 = 293,568` pairs and find
zero disjoint pairs. The explicit lower witness has length 41, gap 21, 225
used classes, zero support overlaps, zero port failures, and digest
`36e1858f9ec7adc315496ea88b71d84ddb328cb9954a506ad91a5088ae7d6f7e`.
Together these give `M_7(21)=41`
(`audit_agents/capacity/findings.md:166-218`).

One claim-bundle sentence is refuted without affecting the zero:

```text
48 unique G<=20 jobs        794,286 pairs
49 executions with repeat  794,358 pairs
repeated diagnostic             72 pairs
```

The prose attributes 794,358 pairs to 48 joins, but that total includes a
disclosed repeated 72-pair diagnostic. Allocation coverage remains complete
(`audit_agents/capacity/findings.md:220-242`).

## Task 2: finite n=7 port algebra

The independent enumerator builds rotation classes, marked loops, ports,
`P`, `Q`, incidences, and successors from the paper definitions. It imports
neither the claim bundle nor a(6) code.

At n=7 it confirms:

- 5,040 states, 720 rotation classes, and 840 marked loops;
- exactly six physical port successors per state;
- `Q` has order 5 and 1,008 orbits, all of size 5;
- among 30,240 port-compatible ordered pairs, exactly 5,040 are
  class-disjoint, one per source, always `Q(source)`;
- every maximal full run has cap 5;
- every improper skip has shared-class count 2;
- the successor-overlap wall is `(3,3,6,6,6,6)` for every state;
- all `pro-L2` inputs have zero failures;
- all `pro-L3` inputs have zero failures, including 30,240 transfer pairs and
  all 63 nonempty subsets of a 6-cycle.

The same code reproduces the complete n=6 calibration, including `Q` order 4,
180 size-4 orbits, and wall `(3,3,5,5,5,5)`
(`audit_agents/premises_dp/findings.md:51-113`; machine receipt:
`audit_agents/premises_dp/port_premises_receipt.json`).

## Task 3: the partition lower bound

Every consecutive subchain retains exact boundaries, support disjointness,
macro distinctness, and its own additive macro-gap budget. Splitting a chain
therefore yields disjoint budget pieces, so

```text
G(C) >= r(k) + D(L-k)
```

for every `k`; taking the maximum in the recurrence is the correct direction
(`audit_agents/premises_dp/findings.md:136-158`).

The independent DP reproduces the conservative partition-closure cap

```text
W(21,30,36,38,42,48,54,60,62,63,64,65,66)
= (41,61,71,75,82,95,106,117,120,122,124,125,130).
```

This `W` is the derived upper envelope for one-chain capacity, not a claim that
the true large-budget capacity is exactly 130. At the critical boundary,
`D(130)=66` and `D(131)=67`; a maximizing
partition is `42+42+41+6` with certified lower costs `22+22+21+2=67`
(`audit_agents/premises_dp/findings.md:160-180`).

Precision correction: `M_7(21)=41` proves only `r(42)>=22`, not equality.
The DP uses 22 as a lower bound, so the conclusion is sound and possibly
weaker than the truth. Sensitivity analysis shows that only the adverse change
`M_7(21): 41 -> 42` raises `W(66)` to 131; this is why the M21 seam zero is
decisive (`audit_agents/premises_dp/findings.md:182-211`).

## Task 4: all levels and the two new refinements

The independent scalar audit uses exactly

```text
0 <= l <= delta
e = delta-l
0 <= s <= 6l
0 <= j <= e
0 <= beta <= j
```

and deliberately omits the stronger a(6) filters. Its census is:

```text
delta       0   1   2    3    4    5    6     7     8     9    10    11
branches    1  10  40  110  245  476  840  1380  2145  3190  4576  6370
master      0   0   0    0    0    0    0     0     0     0     0    62
```

The total through level 8 is 5,247. At level 11 the blockwise stage leaves 14
branches and the endpoint stage leaves zero
(`audit_agents/delta_refinement/findings.md:52-83`).

### Blockwise intervalization

The formal statement uses a safe domination/relaxation:

- one-block incidence trees and blocks of multi-block singleton components
  move into the relaxed macro pool;
- cyclic and multi-loop/multi-block components remain hard.

The n=7 analogue of the historical Pattern-1 witness exists: two full loops,
one shared class, a proper 12-incidence ribbon cycle split `7+5`, cut states in
different `P`-orbits, and neither piece an interval macro. The bundle
classifies that witness as hard, so it is not consumed by the relaxation and
does not refute the refinement
(`audit_agents/delta_refinement/findings.md:85-116`).

### Full-endpoint tax

The appended `(z,0)` macro is admissible because fullness supplies its complete
support, incidence components partition class vertices, the actual preceding
boundary satisfies the exact port equation, and disjoint nonempty supports
also guarantee macro distinctness. This does not assume the open general
multi-loop port conjecture
(`audit_agents/delta_refinement/findings.md:118-142`).

Removing `K` hard occurrences leaves `K+1` clean regions. The max-plus DP
optimizes over every additive budget partition. Empty regions are handled by a
safe upper envelope, including adjacent hard blocks. If any hard component is
deficient, the clean budget loses at least one; all four such alternatives
fall below the required count. Hence every survivor is forced full
(`audit_agents/delta_refinement/findings.md:144-170`).

The four independent portfolio rows are:

| `s` | `q_A` | `h_A` | `K` | `G` | `N` | untaxed | deficient | taxed |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 4 | 8 | 38 | 119 | 120 | 117 | 112 |
| 6 | 4 | 4 | 8 | 36 | 117 | 117 | 113 | 109 |
| 6 | 5 | 5 | 10 | 30 | 115 | 115 | 111 | 105 |
| 6 | 6 | 6 | 12 | 24 | 113 | 113 | 109 | 101 |

The taxed margins are 7, 8, 10, and 12
(`audit_agents/delta_refinement/findings.md:160-189`).

The dispatch's claimed minimum-margin subresult is numerically false in the
stronger direction. Under the current uniform partition closure, level 8 has
minimum margin 27, not 1; its cited branch has `kappa=128` versus
`W(48)=95`, margin 33, not capacity 127. This correction strengthens the
zero and does not affect the theorem
(`audit_agents/delta_refinement/findings.md:15-25`).

## Task 5: n-uniformity of imported statements

The length identity, rotation simplification, split tax, block identity,
confinement, component grading, exact-chain definition, master-capacity
counting, and canonical-scope induction are genuinely n-uniform after
replacing constants by their n-formulas. The finite port/interface algebra,
`pro-L2`, and `pro-L3` are uniform arguments with n-specific inputs; Task 2
checks those inputs exhaustively at n=7
(`audit_agents/premises_dp/findings.md:216-234`).

An earlier historical checkpoint said the `pro-L3` argument had not arrived,
but the current reference package contains the later sigma-bijectivity proof,
marks the lemma proved, and ships its n=6 verifier. This audit ran that
verifier and independently checked all four finite inputs at cycle size 6
(`audit_agents/premises_dp/findings.md:236-266`).

No n=7 finite-premise gap remains in the imported clean-macro or
master-capacity layer. The open general multi-loop `Q`-chain conjecture is not
consumed by this candidate; exact-chain capacity is applied only after the
clean one-block theorem (`audit_agents/premises_dp/findings.md:268-292`).

This register remains explicitly conditional on the imported theorem
statements and the prior all-object induction rung; this audit did not attempt
to re-prove the entire a(6) project from first principles.

## Task 6: clean replay and verifier integrity

The full one-command replay completed under Python 3.12.12. It rebuilt both
C++ programs, ran the direct searches, all 48+3 primary joins, both long
independent groups, M21 refinement, the delta-12 frontier, and the final audit.
Twelve of fourteen compared outputs are byte-identical. The two differences
are presentation-only:

- the runtime-normalization regex leaves a scientific-notation exponent in
  `a7_macro_chain_0_10.log`;
- the delta-12 log names `frontier_check.csv` rather than
  `A7_DELTA12_FRONTIER.csv`.

The 332-row frontier CSV is byte-identical and all mathematical counts and
witnesses match (`audit_agents/hygiene/findings.md:12-23`).

The source-level pruning audit finds:

- the direct C++ DFS has only definition/budget legality cuts;
- the seam DFS has a necessary exact-cost impossibility cut and exact
  support-mask deduplication after endpoint normalization;
- `a7_m21_refine.py` does have a remaining-length upper-bound cut, contrary to
  a blanket “no pruning” reading, but it depends only on capacities already
  established through budget 20 and is not circular;
- `a7_capacity_refine.py` hardcodes the displayed table and checks it against
  other receipts; it is not a standalone derivation of that table;
- no n=6 constant leak was found
  (`audit_agents/delta_refinement/findings.md:191-220`).

Three hygiene defects matter for public verification:

1. `replay_all.sh` uses an unversioned `python3` with no minimum-version guard.
   System Python 3.9.6 fails at `int.bit_count()`; Python 3.12.12 completes.
2. The bundle has 66 bare `assert` statements. A mutated M21 receipt fails
   normally but returns success and prints `PASS audit` under
   `PYTHONOPTIMIZE=1`.
3. `replay_all.sh` recursively deletes its caller-supplied work path without a
   safety guard.

These do not negate the clean replay or the independent receipts, but they
prevent the delivered verifier from being referee-grade
(`audit_agents/hygiene/findings.md:25-58`).

## Corrections required before release

The mathematical bound need not be weakened, but a corrected release should:

1. ship the independent `delta=9,10` receipt or include and bind the predecessor
   5895 verifier;
2. change “48 joins / 794,358 pairs” to “48 unique joins / 794,286 pairs,”
   noting that 794,358 counts a repeated diagnostic execution;
3. replace the claimed level-8 margin 1 with the current uniform-`W` result:
   minimum 27, cited branch margin 33;
4. replace `r(42)=22` with the sufficient statement `r(42)>=22`;
5. describe `W(66)=130` as a conservative partition-closure cap, not an exact
   large-budget capacity;
6. describe `E(g)` for empty regions as a safe upper envelope, not an equality;
7. require Python 3.10+ and pin the tested interpreter for deterministic replay;
8. replace load-bearing bare assertions with explicit failure checks and reject
   optimized execution;
9. guard work-directory deletion and fix scientific-notation normalization;
10. retain the inherited a(6) conditionality explicitly, and keep the claim
   quarantined until an independent reviewer reruns the
   package, preferably on separate hardware.

## Independence and limitations

The capacity, finite-premise/DP, delta/refinement, and hygiene audits were
conducted as separate workstreams with distinct implementations. Definition-
only scripts do not import bundle code where independence is claimed. Rebuilt
bundle code and clean-room code are labelled separately.

All work ran on one Apple Silicon host. The clean-room direct `G=12` attempt
was stopped after exceeding 10 GB; the rebuilt unpruned C++ result supplies
that direct entry, while seam completeness and other independent checks cover
the remainder. This audit is strong computational and mathematical evidence,
but it is not independent hardware replication or a formal proof assistant
development.

## Final disposition

**No defect found lowers the bound. `a(7) >= 5896` survives as a computation
and as a mathematical consequence of the imported theorem layer. It does not
yet meet referee-grade release standards.**

The claim should remain quarantined until the correction list above is applied
and a coordinator decides whether to request external rerun or formalization.
