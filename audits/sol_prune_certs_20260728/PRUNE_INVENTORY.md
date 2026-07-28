# Production prune inventory

**Audit date:** 2026-07-28  
**Scope:** every production prune inventoried under the Sol-C round-2 brief  
**Reading rule:** FAILED first, then INSUFFICIENT, then CERTIFIED; INDEX files carry no independent verdict.

The registry below is one-to-one with every non-AppleDouble Markdown file in `certificates/`. Five index documents replace earlier bundled certificates and point to one-site child certificates. Explicit fail-stopped tails that have no positive certificate are listed in the owning fragments and summarized below.

## Certificate-document accounting

| Verdict/role | Count |
|---|---:|
| FAILED | 6 |
| INSUFFICIENT | 7 |
| CERTIFIED per-site documents | 190 |
| INDEX only | 5 |
| **Total** | **208** |

## Fifteen Risk-D owner classes

| Owner | Local prune result | Exact boundary | Tier consequence |
|---|---|---|---|
| `cellclass:d4-l1s1j3-metric` | CERTIFIED | 17 J3 sites | bundle `L`; no promotion |
| `cellclass:d4-l1s2j3-f1pp` | INSUFFICIENT | beta-zero `h=3,J_good=1` source/receipt absent | keep evidence gap; no promotion |
| `cellclass:d4-l1s3j3-delta2` | INSUFFICIENT | beta-zero digest-only packet-key substitution | stop digest tail; no promotion |
| `cellclass:d4-l2j1-column` | FAILED site, bounded rescue | `s1_full_hash.py` default wrongly includes four singleton kernels | credit only direct-singleton plus `[4,139)` replay; no promotion |
| `cellclass:d4-l2j2-column` | FAILED S3-S6 artifacts | S3/S4 use registered recuts; S5/S6 are reopened | split row and wire repair gaps; S7/S8 bundle only |
| `cellclass:d4-l2s1j2-metric` | CERTIFIED | packed l2 s1 consumer | bundle `L`; no promotion |
| `cellclass:d4-l2s2j2-column-end` | CERTIFIED | packed l2 s2 consumer | bundle `L`; no promotion |
| `cellclass:d4-l3s1-metric` | CERTIFIED, canonical | low-s l3 | shared bundle `L`; no promotion |
| `cellclass:d4-l3s2` | CERTIFIED, canonical | low-s l3 | shared bundle `L`; no promotion |
| `cellclass:d4-l3s3` | CERTIFIED, canonical | low-s l3 | shared bundle `L`; no promotion |
| `cellclass:d4-l3s4` | CERTIFIED, canonical | low-s l3 | shared bundle `L`; no promotion |
| `cellclass:d4-s1j2-twocolour` | CERTIFIED | twocolour s1 | bundle `L`; no promotion |
| `cellclass:d4-s2j2-twocolour` | CERTIFIED | twocolour s2 | bundle `L`; no promotion |
| `cellclass:d4-s3j2-twocolour` | CERTIFIED | twocolour s3 | bundle `L`; no promotion |
| `cellclass:d4-s4j2-twocolour` | CERTIFIED | twocolour s4 | bundle `L`; no promotion |

All fifteen retain the campaign-wide raw-to-packed forward-simulation obligation `gap:continuation-abstraction`; local prune preservation does not close O5.

## Fail-stopped or unavailable tails

- S3/S4/S5/S6 `(2,2),j=2` families stop at the failed sites named in `COLUMN_INVENTORY_FRAGMENT.md`; S3/S4 have separate registered recuts, while S5/S6 require new empty-aware replays.
- The generic R0/R1 family stops at the completeness type gate; the five already-seen local sites remain insufficient and provider tails were not swept after stop.
- The L1/S3 beta-zero packet-key chain stops at digest substitution; merge, solve, orbit, and physical-port consumers receive no positive credit.
- The distributed L2/J1 default hash invocation stops at its invalid exact-complement scope. The separately bound singleton direct checks and intended two-loop replay rescue the cell, not that program point.
- The L1/S2 `h=3,J_good=1` branch has no inspectable producer; it is an initialization/coverage gap rather than a demonstrated false zero.

## Normative inventory fragments

- [Four Risk-D owners](RISK_D_INVENTORY_FRAGMENT.md)
- [Low-s l3 Risk-D owners](RISK_D_L3_LOW_FRAGMENT.md)
- [Packed and twocolour Risk-D owners](RISK_D_TWOCOLOR_FRAGMENT.md)
- [`(2,2),j=2` column](COLUMN_INVENTORY_FRAGMENT.md)
- [l3 residual and kernel path](L3_INVENTORY_FRAGMENT.md)
- [R0/R1 refinement path](R0R1_INVENTORY_FRAGMENT.md)

Those fragments record exact production order, stopped tails, negative inventory findings, independently checked boundaries, and the owning-cell scope. O7 entries are symmetry quotients only; they are not relabelled as O6 evidence.

## Complete severity-ordered certificate registry

| Certificate | Category | Verdict/role |
|---|---|---|
| [certificates/P1-L2J1-HASH-EXACT-COMPLEMENT-SCOPE.md](certificates/P1-L2J1-HASH-EXACT-COMPLEMENT-SCOPE.md) | INV | FAILED |
| [certificates/P1-R0R1-COMPLETE-TYPE-GATE.md](certificates/P1-R0R1-COMPLETE-TYPE-GATE.md) | DIRECT (terminal empty-stream verdict gate) | FAILED |
| [certificates/P1-S3-EMPTY-REGION-DROP.md](certificates/P1-S3-EMPTY-REGION-DROP.md) | DIRECT | FAILED |
| [certificates/P1-S4-CASE-ARITY-STREAM-DROP.md](certificates/P1-S4-CASE-ARITY-STREAM-DROP.md) | DIRECT (loader/early-stream failure) | FAILED |
| [certificates/P1-S5-FULLFULL-OUTER-EMPTY-DROP.md](certificates/P1-S5-FULLFULL-OUTER-EMPTY-DROP.md) | DIRECT, equivalently a failed SUB claim | FAILED |
| [certificates/P1-S6-FULLFULL-OUTER-EMPTY-DROP.md](certificates/P1-S6-FULLFULL-OUTER-EMPTY-DROP.md) | DIRECT, equivalently a failed SUB claim | FAILED |
| [certificates/P1-L1S2-H3-SWEEP-PRODUCER-GAP.md](certificates/P1-L1S2-H3-SWEEP-PRODUCER-GAP.md) | DIRECT (claimed finite sweep; implementation unavailable) | INSUFFICIENT |
| [certificates/P1-L1S3-PACKET-KEY-DIGEST-IDENTITY.md](certificates/P1-L1S3-PACKET-KEY-DIGEST-IDENTITY.md) | SUB | INSUFFICIENT |
| [certificates/P4-R0-CLEAN-OVERLAP-GATES.md](certificates/P4-R0-CLEAN-OVERLAP-GATES.md) | INV / DIRECT | INSUFFICIENT |
| [certificates/P4-R0-PORT-WEIGHT-GATE.md](certificates/P4-R0-PORT-WEIGHT-GATE.md) | DIRECT | INSUFFICIENT |
| [certificates/P4-R1-OMEGA-BOUND.md](certificates/P4-R1-OMEGA-BOUND.md) | BND | INSUFFICIENT |
| [certificates/P4-R1-OWNERSHIP-COLLISION-GATES.md](certificates/P4-R1-OWNERSHIP-COLLISION-GATES.md) | INV | INSUFFICIENT |
| [certificates/P4-R1-SCHEMA-SUPPORT-GATES.md](certificates/P4-R1-SCHEMA-SUPPORT-GATES.md) | DIRECT / INV | INSUFFICIENT |
| [certificates/G2-P01A-CHAIN-BUDGET.md](certificates/G2-P01A-CHAIN-BUDGET.md) | INV | CERTIFIED |
| [certificates/G2-P01B-CHAIN-DISJOINT.md](certificates/G2-P01B-CHAIN-DISJOINT.md) | INV | CERTIFIED |
| [certificates/G2-P01C-ENDPOINT-MODE.md](certificates/G2-P01C-ENDPOINT-MODE.md) | INV | CERTIFIED |
| [certificates/G2-P02A-LAYOUT-RESIDUAL.md](certificates/G2-P02A-LAYOUT-RESIDUAL.md) | DIRECT | CERTIFIED |
| [certificates/G2-P02B-NO-LAYOUT-GEOMETRY.md](certificates/G2-P02B-NO-LAYOUT-GEOMETRY.md) | DIRECT | CERTIFIED |
| [certificates/G2-P03-RECORD-IDENTITY.md](certificates/G2-P03-RECORD-IDENTITY.md) | SUB | CERTIFIED |
| [certificates/G2-P04-CATEGORY-INTERN.md](certificates/G2-P04-CATEGORY-INTERN.md) | SUB | CERTIFIED |
| [certificates/G2-P05A-BETA-J-CAPACITY.md](certificates/G2-P05A-BETA-J-CAPACITY.md) | BND | CERTIFIED |
| [certificates/G2-P05B-BETA-JMINUS1-CAPACITY.md](certificates/G2-P05B-BETA-JMINUS1-CAPACITY.md) | BND | CERTIFIED |
| [certificates/G2-P06-FIRST-STATE-QUOTIENT.md](certificates/G2-P06-FIRST-STATE-QUOTIENT.md) | DIRECT (O7 symmetry quotient) | CERTIFIED |
| [certificates/G2-P07-COLOR-QUOTIENT.md](certificates/G2-P07-COLOR-QUOTIENT.md) | DIRECT (O7 symmetry quotient) | CERTIFIED |
| [certificates/G2-P08A-REVERSAL-ANTIISOMETRY.md](certificates/G2-P08A-REVERSAL-ANTIISOMETRY.md) | DIRECT (O7 symmetry quotient) | CERTIFIED |
| [certificates/G2-P08B-REVERSAL-BRANCH-MAP.md](certificates/G2-P08B-REVERSAL-BRANCH-MAP.md) | DIRECT (O7 symmetry quotient) | CERTIFIED |
| [certificates/G2-P09A-S7-FOUND-EARLY.md](certificates/G2-P09A-S7-FOUND-EARLY.md) | DIRECT | CERTIFIED |
| [certificates/G2-P09B-S8-FOUND-EARLY.md](certificates/G2-P09B-S8-FOUND-EARLY.md) | DIRECT | CERTIFIED |
| [certificates/P1-J3-CASE-RESOURCE.md](certificates/P1-J3-CASE-RESOURCE.md) | DIRECT / BND | CERTIFIED |
| [certificates/P1-J3-CLEAN-EXTEND.md](certificates/P1-J3-CLEAN-EXTEND.md) | DIRECT | CERTIFIED |
| [certificates/P1-J3-DIRECT-JOINS.md](certificates/P1-J3-DIRECT-JOINS.md) | DIRECT | CERTIFIED |
| [certificates/P1-J3-EMPTY-CATEGORY.md](certificates/P1-J3-EMPTY-CATEGORY.md) | DIRECT / SUB | CERTIFIED |
| [certificates/P1-J3-FOURFULL-ENDPOINT.md](certificates/P1-J3-FOURFULL-ENDPOINT.md) | INV | CERTIFIED |
| [certificates/P1-J3-JOIN-CACHES.md](certificates/P1-J3-JOIN-CACHES.md) | SUB | CERTIFIED |
| [certificates/P1-J3-KERNEL-DEDUP.md](certificates/P1-J3-KERNEL-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P1-J3-KERNEL-LOOPPAIR.md](certificates/P1-J3-KERNEL-LOOPPAIR.md) | INV | CERTIFIED |
| [certificates/P1-J3-KERNEL-STRATUM.md](certificates/P1-J3-KERNEL-STRATUM.md) | DIRECT | CERTIFIED |
| [certificates/P1-J3-LAYOUT-CACHE.md](certificates/P1-J3-LAYOUT-CACHE.md) | SUB / BND | CERTIFIED |
| [certificates/P1-J3-PATH-COVER.md](certificates/P1-J3-PATH-COVER.md) | DIRECT | CERTIFIED |
| [certificates/P1-J3-PATH-ORDER-NORMALIZE.md](certificates/P1-J3-PATH-ORDER-NORMALIZE.md) | O7 | CERTIFIED |
| [certificates/P1-J3-PROPER-TRANSITION-ONLY.md](certificates/P1-J3-PROPER-TRANSITION-ONLY.md) | INV | CERTIFIED |
| [certificates/P1-J3-SK-EXCHANGE.md](certificates/P1-J3-SK-EXCHANGE.md) | O7 | CERTIFIED |
| [certificates/P1-J3-T4-LAYOUT-BOUND.md](certificates/P1-J3-T4-LAYOUT-BOUND.md) | BND | CERTIFIED |
| [certificates/P1-J3-TERMINAL-EARLY.md](certificates/P1-J3-TERMINAL-EARLY.md) | DIRECT | CERTIFIED |
| [certificates/P1-J3-TWO-SHAPE-JOB-DROP.md](certificates/P1-J3-TWO-SHAPE-JOB-DROP.md) | BND / INV | CERTIFIED |
| [certificates/P1-L1S2-CHECKPOINT-SKIP.md](certificates/P1-L1S2-CHECKPOINT-SKIP.md) | SUB/DIRECT | CERTIFIED |
| [certificates/P1-L1S2-CHOICE-DEDUP.md](certificates/P1-L1S2-CHOICE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P1-L1S2-COMPLETION-GROUP-GATE.md](certificates/P1-L1S2-COMPLETION-GROUP-GATE.md) | INV/DIRECT | CERTIFIED |
| [certificates/P1-L1S2-COVER-QUOTIENT.md](certificates/P1-L1S2-COVER-QUOTIENT.md) | O7 | CERTIFIED |
| [certificates/P1-L1S2-DP-STATE-DEDUP.md](certificates/P1-L1S2-DP-STATE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P1-L1S2-DP-SUCCESSOR-GATES.md](certificates/P1-L1S2-DP-SUCCESSOR-GATES.md) | INV/BND | CERTIFIED |
| [certificates/P1-L1S2-DP-TERMINAL.md](certificates/P1-L1S2-DP-TERMINAL.md) | DIRECT | CERTIFIED |
| [certificates/P1-L1S2-H2-BRANCH-SHAPE.md](certificates/P1-L1S2-H2-BRANCH-SHAPE.md) | INV | CERTIFIED |
| [certificates/P1-L1S2-H2-EARLY-WITNESS.md](certificates/P1-L1S2-H2-EARLY-WITNESS.md) | DIRECT | CERTIFIED |
| [certificates/P1-L1S2-H2-PACKET-BOUNDS.md](certificates/P1-L1S2-H2-PACKET-BOUNDS.md) | BND/INV | CERTIFIED |
| [certificates/P1-L1S2-H2-PACKET-COLUMNS.md](certificates/P1-L1S2-H2-PACKET-COLUMNS.md) | INV/DIRECT | CERTIFIED |
| [certificates/P1-L1S2-LOCAL-MATCHING-BOUND.md](certificates/P1-L1S2-LOCAL-MATCHING-BOUND.md) | BND | CERTIFIED |
| [certificates/P1-L1S2-LOCAL-PATH-FACTOR.md](certificates/P1-L1S2-LOCAL-PATH-FACTOR.md) | INV/BND/DIRECT | CERTIFIED |
| [certificates/P1-L1S2-OPTION-DEDUP.md](certificates/P1-L1S2-OPTION-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P1-L1S3-BETA1-COMPONENT-PORTS.md](certificates/P1-L1S3-BETA1-COMPONENT-PORTS.md) | INV/SUB/DIRECT | CERTIFIED |
| [certificates/P1-L1S3-BETA1-KERNEL-GATE.md](certificates/P1-L1S3-BETA1-KERNEL-GATE.md) | INV/DIRECT | CERTIFIED |
| [certificates/P1-L1S3-ENTERED-COVER-ENUMERATION.md](certificates/P1-L1S3-ENTERED-COVER-ENUMERATION.md) | BND/INV/SUB | CERTIFIED |
| [certificates/P1-L1S3-RIGID-SKELETON-GATE.md](certificates/P1-L1S3-RIGID-SKELETON-GATE.md) | INV/DIRECT | CERTIFIED |
| [certificates/P1-L2J1-BETA1-UNICYCLE.md](certificates/P1-L2J1-BETA1-UNICYCLE.md) | INV/SUB/DIRECT/O7 | CERTIFIED |
| [certificates/P1-L2J1-CHAIN-BUDGET.md](certificates/P1-L2J1-CHAIN-BUDGET.md) | BND/INV | CERTIFIED |
| [certificates/P1-L2J1-CHAIN-RECORD-DEDUP.md](certificates/P1-L2J1-CHAIN-RECORD-DEDUP.md) | SUB/O7 | CERTIFIED |
| [certificates/P1-L2J1-EMPTY-TAIL-UNREACHABLE.md](certificates/P1-L2J1-EMPTY-TAIL-UNREACHABLE.md) | INV/DIRECT | CERTIFIED |
| [certificates/P1-L2J1-EXACT-TREE-EXPANSION.md](certificates/P1-L2J1-EXACT-TREE-EXPANSION.md) | INV/BND/DIRECT | CERTIFIED |
| [certificates/P1-L2J1-FOURFULL-MODE.md](certificates/P1-L2J1-FOURFULL-MODE.md) | INV | CERTIFIED |
| [certificates/P1-L2J1-KERNEL-NORMALIZATION.md](certificates/P1-L2J1-KERNEL-NORMALIZATION.md) | O7/SUB | CERTIFIED |
| [certificates/P1-L2J1-KERNEL-PATH-COVERS.md](certificates/P1-L2J1-KERNEL-PATH-COVERS.md) | INV/BND/SUB | CERTIFIED |
| [certificates/P1-L2J1-LAYOUT-RESOURCE.md](certificates/P1-L2J1-LAYOUT-RESOURCE.md) | BND/INV | CERTIFIED |
| [certificates/P1-L2J1-MASK-SEAM-FILTERS.md](certificates/P1-L2J1-MASK-SEAM-FILTERS.md) | INV/DIRECT | CERTIFIED |
| [certificates/P1-L2J1-POSITIVE-EARLY.md](certificates/P1-L2J1-POSITIVE-EARLY.md) | DIRECT | CERTIFIED |
| [certificates/P1-L2J1-R1-CONSTRAINT-DEDUP.md](certificates/P1-L2J1-R1-CONSTRAINT-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P1-L2J1-R1-MANDATORY-SUPPORT.md](certificates/P1-L2J1-R1-MANDATORY-SUPPORT.md) | INV/BND | CERTIFIED |
| [certificates/P1-L2J1-REPLAY-SHARD-COVER.md](certificates/P1-L2J1-REPLAY-SHARD-COVER.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-ENGINE-ALLOWED-LOOP-BOUND.md](certificates/P3-L3-ENGINE-ALLOWED-LOOP-BOUND.md) | BND / DIRECT | CERTIFIED |
| [certificates/P3-L3-ENGINE-COVER-CACHE.md](certificates/P3-L3-ENGINE-COVER-CACHE.md) | SUB | CERTIFIED |
| [certificates/P3-L3-ENGINE-LOOP-CAP.md](certificates/P3-L3-ENGINE-LOOP-CAP.md) | BND | CERTIFIED |
| [certificates/P3-L3-ENGINE-PATH-LABEL-QUOTIENT.md](certificates/P3-L3-ENGINE-PATH-LABEL-QUOTIENT.md) | O7 / DIRECT | CERTIFIED |
| [certificates/P3-L3-ENGINE-STRUCTURAL-CACHE.md](certificates/P3-L3-ENGINE-STRUCTURAL-CACHE.md) | SUB | CERTIFIED |
| [certificates/P3-L3-GENERATOR-CANONICAL-ROOT-QUOTIENT.md](certificates/P3-L3-GENERATOR-CANONICAL-ROOT-QUOTIENT.md) | O7 | CERTIFIED |
| [certificates/P3-L3-GENERATOR-CONNECTED-ATTACHMENT.md](certificates/P3-L3-GENERATOR-CONNECTED-ATTACHMENT.md) | INV / DIRECT | CERTIFIED |
| [certificates/P3-L3-GENERATOR-EMPTY-FRONTIER-STOP.md](certificates/P3-L3-GENERATOR-EMPTY-FRONTIER-STOP.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-GENERATOR-EXPANSION-ELIGIBILITY.md](certificates/P3-L3-GENERATOR-EXPANSION-ELIGIBILITY.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-GENERATOR-FINAL-EDGE-DEDUP.md](certificates/P3-L3-GENERATOR-FINAL-EDGE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P3-L3-GENERATOR-FROZEN-STATE-DEDUP.md](certificates/P3-L3-GENERATOR-FROZEN-STATE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P3-L3-GENERATOR-RESOURCE-FEASIBILITY.md](certificates/P3-L3-GENERATOR-RESOURCE-FEASIBILITY.md) | BND | CERTIFIED |
| [certificates/P3-L3-GENERATOR-ROOT-CONSTRAINTS.md](certificates/P3-L3-GENERATOR-ROOT-CONSTRAINTS.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-GENERATOR-SUBSET-DEFICIENCY.md](certificates/P3-L3-GENERATOR-SUBSET-DEFICIENCY.md) | DIRECT / SUB | CERTIFIED |
| [certificates/P3-L3-GENERATOR-TERMINAL-CONSTRAINTS.md](certificates/P3-L3-GENERATOR-TERMINAL-CONSTRAINTS.md) | DIRECT / INV | CERTIFIED |
| [certificates/P3-L3-METRIC-COVER-DEDUP-QUOTIENT.md](certificates/P3-L3-METRIC-COVER-DEDUP-QUOTIENT.md) | SUB / O7 | CERTIFIED |
| [certificates/P3-L3-METRIC-LINK-COUNT-BOUND.md](certificates/P3-L3-METRIC-LINK-COUNT-BOUND.md) | BND | CERTIFIED |
| [certificates/P3-L3-METRIC-PATH-INVARIANTS.md](certificates/P3-L3-METRIC-PATH-INVARIANTS.md) | INV / DIRECT | CERTIFIED |
| [certificates/P3-L3-METRIC-TRANSITION-TARGET-DEDUP.md](certificates/P3-L3-METRIC-TRANSITION-TARGET-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P3-L3-S10-ADJACENCY-TARGET-DEDUP.md](certificates/P3-L3-S10-ADJACENCY-TARGET-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P3-L3-S10-COMPLETE-VERTEX-COVER-GATE.md](certificates/P3-L3-S10-COMPLETE-VERTEX-COVER-GATE.md) | INV / DIRECT | CERTIFIED |
| [certificates/P3-L3-S10-COMPONENT-SEEN-DEDUP.md](certificates/P3-L3-S10-COMPONENT-SEEN-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P3-L3-S10-COVER-RECORD-DEDUP.md](certificates/P3-L3-S10-COVER-RECORD-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P3-L3-S10-CYCLE-REJECTION.md](certificates/P3-L3-S10-CYCLE-REJECTION.md) | INV | CERTIFIED |
| [certificates/P3-L3-S10-EXACT-LINK-COUNT-GATE.md](certificates/P3-L3-S10-EXACT-LINK-COUNT-GATE.md) | DIRECT / BND | CERTIFIED |
| [certificates/P3-L3-S10-FIXED-PORT-AND-WITNESS-STOP.md](certificates/P3-L3-S10-FIXED-PORT-AND-WITNESS-STOP.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-S10-INDEGREE-ONE-GATE.md](certificates/P3-L3-S10-INDEGREE-ONE-GATE.md) | INV | CERTIFIED |
| [certificates/P3-L3-S10-LINK-COUNT-REACHABILITY-BOUND.md](certificates/P3-L3-S10-LINK-COUNT-REACHABILITY-BOUND.md) | BND | CERTIFIED |
| [certificates/P3-L3-S10-ONE-HOLE-FEASIBILITY.md](certificates/P3-L3-S10-ONE-HOLE-FEASIBILITY.md) | INV / BND / DIRECT | CERTIFIED |
| [certificates/P3-L3-S10-ONE-HOLE-TREE-DEDUP.md](certificates/P3-L3-S10-ONE-HOLE-TREE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P3-L3-S10-PATH-LABEL-QUOTIENT.md](certificates/P3-L3-S10-PATH-LABEL-QUOTIENT.md) | O7 | CERTIFIED |
| [certificates/P3-L3-S10-REPEATED-VERTEX-GATE.md](certificates/P3-L3-S10-REPEATED-VERTEX-GATE.md) | INV | CERTIFIED |
| [certificates/P3-L3-S10-SUPPORT-CANDIDATE-COST-GATE.md](certificates/P3-L3-S10-SUPPORT-CANDIDATE-COST-GATE.md) | BND / DIRECT | CERTIFIED |
| [certificates/P3-L3-S10-TWO-START-GATE.md](certificates/P3-L3-S10-TWO-START-GATE.md) | INV / DIRECT | CERTIFIED |
| [certificates/P3-L3-S11-PARTIAL-CONFLICT-BOUND.md](certificates/P3-L3-S11-PARTIAL-CONFLICT-BOUND.md) | BND | CERTIFIED |
| [certificates/P3-L3-S9-A2-BOUNDARY-GATE.md](certificates/P3-L3-S9-A2-BOUNDARY-GATE.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-S9-CONFLICT-COST-BOUND.md](certificates/P3-L3-S9-CONFLICT-COST-BOUND.md) | BND | CERTIFIED |
| [certificates/P3-L3-S9-ELIGIBLE-ROOT-REQUIRED-GATE.md](certificates/P3-L3-S9-ELIGIBLE-ROOT-REQUIRED-GATE.md) | DIRECT / INV | CERTIFIED |
| [certificates/P3-L3-S9-FRONTIER-STATE-DEDUP.md](certificates/P3-L3-S9-FRONTIER-STATE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/P3-L3-S9-NONEMPTY-MIDDLE-INVARIANT.md](certificates/P3-L3-S9-NONEMPTY-MIDDLE-INVARIANT.md) | INV | CERTIFIED |
| [certificates/P3-L3-S9-R0-BOUNDARY-GATE.md](certificates/P3-L3-S9-R0-BOUNDARY-GATE.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-S9-R01-DISJOINTNESS.md](certificates/P3-L3-S9-R01-DISJOINTNESS.md) | INV | CERTIFIED |
| [certificates/P3-L3-S9-R2-CACHES.md](certificates/P3-L3-S9-R2-CACHES.md) | SUB | CERTIFIED |
| [certificates/P3-L3-S9-R2-DISJOINT-BOUNDARY-GATES.md](certificates/P3-L3-S9-R2-DISJOINT-BOUNDARY-GATES.md) | INV / DIRECT | CERTIFIED |
| [certificates/P3-L3-S9-R2-ELIGIBLE-FULL-LOOPS.md](certificates/P3-L3-S9-R2-ELIGIBLE-FULL-LOOPS.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-S9-R2-PORT-GATES.md](certificates/P3-L3-S9-R2-PORT-GATES.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-S9-REQUIRED-LOOP-OUTPUT-GATE.md](certificates/P3-L3-S9-REQUIRED-LOOP-OUTPUT-GATE.md) | DIRECT / INV | CERTIFIED |
| [certificates/P3-L3-S9-TEN-LOOP-CAP.md](certificates/P3-L3-S9-TEN-LOOP-CAP.md) | BND | CERTIFIED |
| [certificates/P3-L3-S9-UNIQUE-ATTACHMENT-GATE.md](certificates/P3-L3-S9-UNIQUE-ATTACHMENT-GATE.md) | INV | CERTIFIED |
| [certificates/P3-L3-S9-USED-LOOP-SKIP.md](certificates/P3-L3-S9-USED-LOOP-SKIP.md) | INV / DIRECT | CERTIFIED |
| [certificates/P3-L3-SUPPORT-MANDATORY-BOUNDARY-CONFLICT.md](certificates/P3-L3-SUPPORT-MANDATORY-BOUNDARY-CONFLICT.md) | DIRECT / INV | CERTIFIED |
| [certificates/RD-L3L-01-SINGLETON-SPLIT-CAPACITY.md](certificates/RD-L3L-01-SINGLETON-SPLIT-CAPACITY.md) | BND / DIRECT — declared proof reduction | CERTIFIED |
| [certificates/RD-L3L-02-ANOMALY-DEFICIENCY-CAPACITY.md](certificates/RD-L3L-02-ANOMALY-DEFICIENCY-CAPACITY.md) | BND — declared proof reduction | CERTIFIED |
| [certificates/RD-L3L-03-SURPLUS-SHAPE-ENVELOPE.md](certificates/RD-L3L-03-SURPLUS-SHAPE-ENVELOPE.md) | INV / DIRECT — declared proof reduction | CERTIFIED |
| [certificates/RD-L3L-04-BETA-BRANCH-DISPATCH.md](certificates/RD-L3L-04-BETA-BRANCH-DISPATCH.md) | INV / DIRECT — declared proof dispatch | CERTIFIED |
| [certificates/RD-L3L-05-CLEAN-CHAIN-RESOURCE-BOUNDS.md](certificates/RD-L3L-05-CLEAN-CHAIN-RESOURCE-BOUNDS.md) | BND / DIRECT | CERTIFIED |
| [certificates/RD-L3L-06-CLEAN-CHAIN-DISJOINTNESS.md](certificates/RD-L3L-06-CLEAN-CHAIN-DISJOINTNESS.md) | INV / DIRECT | CERTIFIED |
| [certificates/RD-L3L-07-CLEAN-CHAIN-RECORD-DEDUP.md](certificates/RD-L3L-07-CLEAN-CHAIN-RECORD-DEDUP.md) | SUB | CERTIFIED |
| [certificates/RD-L3L-08-LAYOUT-CAPACITY-AND-EMPTY-REGIONS.md](certificates/RD-L3L-08-LAYOUT-CAPACITY-AND-EMPTY-REGIONS.md) | BND / DIRECT | CERTIFIED |
| [certificates/RD-L3L-09-ORIENTED-LIST-CACHES.md](certificates/RD-L3L-09-ORIENTED-LIST-CACHES.md) | SUB | CERTIFIED |
| [certificates/RD-L3L-10-JOIN-PORT-AND-DISJOINTNESS.md](certificates/RD-L3L-10-JOIN-PORT-AND-DISJOINTNESS.md) | INV / DIRECT | CERTIFIED |
| [certificates/RD-L3L-11-EXACT-COMPLEMENT-LOOKUP.md](certificates/RD-L3L-11-EXACT-COMPLEMENT-LOOKUP.md) | INV / DIRECT | CERTIFIED |
| [certificates/RD-L3L-12-JOIN-PROJECTION-INDEX.md](certificates/RD-L3L-12-JOIN-PROJECTION-INDEX.md) | SUB / DIRECT | CERTIFIED |
| [certificates/RD-L3L-13-POSITIVE-EARLY-STOP.md](certificates/RD-L3L-13-POSITIVE-EARLY-STOP.md) | DIRECT | CERTIFIED |
| [certificates/RD-L3L-14-CATALOGUE-ROOT-QUOTIENT.md](certificates/RD-L3L-14-CATALOGUE-ROOT-QUOTIENT.md) | O7 | CERTIFIED |
| [certificates/RD-L3L-15-CATALOGUE-STATE-DEDUP.md](certificates/RD-L3L-15-CATALOGUE-STATE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/RD-L3L-16-CATALOGUE-RESOURCE-BOUND.md](certificates/RD-L3L-16-CATALOGUE-RESOURCE-BOUND.md) | BND | CERTIFIED |
| [certificates/RD-L3L-17-CATALOGUE-CONNECTED-ATTACHMENT.md](certificates/RD-L3L-17-CATALOGUE-CONNECTED-ATTACHMENT.md) | INV / DIRECT | CERTIFIED |
| [certificates/RD-L3L-18-CANONICAL-REMOVABLE-LOOP.md](certificates/RD-L3L-18-CANONICAL-REMOVABLE-LOOP.md) | DIRECT / SUB | CERTIFIED |
| [certificates/RD-L3L-19-METRIC-TRANSITION-TARGET-DEDUP.md](certificates/RD-L3L-19-METRIC-TRANSITION-TARGET-DEDUP.md) | SUB | CERTIFIED |
| [certificates/RD-L3L-20-PATH-COVER-FEASIBILITY.md](certificates/RD-L3L-20-PATH-COVER-FEASIBILITY.md) | INV / BND / DIRECT | CERTIFIED |
| [certificates/RD-L3L-21-CATALOGUE-OBSERVABLE-DEDUP.md](certificates/RD-L3L-21-CATALOGUE-OBSERVABLE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/RD-L3L-22-S1-PROPER-ONLY.md](certificates/RD-L3L-22-S1-PROPER-ONLY.md) | INV | CERTIFIED |
| [certificates/RD-L3L-23-HIDDEN-DECORATION-RELAXATION.md](certificates/RD-L3L-23-HIDDEN-DECORATION-RELAXATION.md) | DIRECT / SUB — declared proof projection plus executable relaxed join | CERTIFIED |
| [certificates/RD-P01-CLEAN-LAYOUT-RESOURCE.md](certificates/RD-P01-CLEAN-LAYOUT-RESOURCE.md) | BND / DIRECT | CERTIFIED |
| [certificates/RD-P02-CLEAN-CHAIN-EXPANSION.md](certificates/RD-P02-CLEAN-CHAIN-EXPANSION.md) | BND / INV | CERTIFIED |
| [certificates/RD-P03-ENDPOINT-FOURFULL.md](certificates/RD-P03-ENDPOINT-FOURFULL.md) | INV | CERTIFIED |
| [certificates/RD-P04A-LOOP-PAIR-ADMISSIBILITY.md](certificates/RD-P04A-LOOP-PAIR-ADMISSIBILITY.md) | INV | CERTIFIED |
| [certificates/RD-P04B-INCIDENCE-CARDINALITY.md](certificates/RD-P04B-INCIDENCE-CARDINALITY.md) | BND / INV | CERTIFIED |
| [certificates/RD-P04C-CONNECTED-INCIDENCE-TREE.md](certificates/RD-P04C-CONNECTED-INCIDENCE-TREE.md) | INV | CERTIFIED |
| [certificates/RD-P04D-PATH-LINK-COUNT.md](certificates/RD-P04D-PATH-LINK-COUNT.md) | BND | CERTIFIED |
| [certificates/RD-P04E-PATH-INDEGREE.md](certificates/RD-P04E-PATH-INDEGREE.md) | INV | CERTIFIED |
| [certificates/RD-P04F-PATH-ACYCLIC.md](certificates/RD-P04F-PATH-ACYCLIC.md) | INV | CERTIFIED |
| [certificates/RD-P04G-PATH-START-COUNT.md](certificates/RD-P04G-PATH-START-COUNT.md) | INV | CERTIFIED |
| [certificates/RD-P04H-PATH-SPANNING.md](certificates/RD-P04H-PATH-SPANNING.md) | INV | CERTIFIED |
| [certificates/RD-P05-KERNEL-SIGNATURE-DEDUP.md](certificates/RD-P05-KERNEL-SIGNATURE-DEDUP.md) | SUB / O7 | CERTIFIED |
| [certificates/RD-P06-WEIGHT-EMPTY-REGION.md](certificates/RD-P06-WEIGHT-EMPTY-REGION.md) | INV / DIRECT | CERTIFIED |
| [certificates/RD-P07-SUPPORT-DISJOINTNESS.md](certificates/RD-P07-SUPPORT-DISJOINTNESS.md) | INV | CERTIFIED |
| [certificates/RD-P08-QUERY-CACHE.md](certificates/RD-P08-QUERY-CACHE.md) | SUB | CERTIFIED |
| [certificates/RD-P09-TERMINAL-COMPLETION.md](certificates/RD-P09-TERMINAL-COMPLETION.md) | INV / BND / O7 | CERTIFIED |
| [certificates/RD-P10-SUFFIX-MASK-DEDUP.md](certificates/RD-P10-SUFFIX-MASK-DEDUP.md) | SUB | CERTIFIED |
| [certificates/RD-P11-FULL-BOUNDARY-OBLIGATION.md](certificates/RD-P11-FULL-BOUNDARY-OBLIGATION.md) | INV | CERTIFIED |
| [certificates/RD-P12-ONEHOLE-OMEGA.md](certificates/RD-P12-ONEHOLE-OMEGA.md) | BND / INV | CERTIFIED |
| [certificates/RD-P13A-REQUIRED-LOOP-DEFECT.md](certificates/RD-P13A-REQUIRED-LOOP-DEFECT.md) | O7 | CERTIFIED |
| [certificates/RD-P13B-REQUIRED-INCIDENCE.md](certificates/RD-P13B-REQUIRED-INCIDENCE.md) | INV | CERTIFIED |
| [certificates/RD-P13C-CONNECTED-LOOP-ATTACHMENT.md](certificates/RD-P13C-CONNECTED-LOOP-ATTACHMENT.md) | INV | CERTIFIED |
| [certificates/RD-P13D-LOOP-STATE-DEDUP.md](certificates/RD-P13D-LOOP-STATE-DEDUP.md) | SUB | CERTIFIED |
| [certificates/RD-P13E-TRANSITION-OCCUPANCY.md](certificates/RD-P13E-TRANSITION-OCCUPANCY.md) | INV | CERTIFIED |
| [certificates/RD-P13F-TWO-PATH-EDGE-COUNT.md](certificates/RD-P13F-TWO-PATH-EDGE-COUNT.md) | BND | CERTIFIED |
| [certificates/RD-P13G-TWO-STARTS.md](certificates/RD-P13G-TWO-STARTS.md) | INV | CERTIFIED |
| [certificates/RD-P13H-COVER-ACYCLIC.md](certificates/RD-P13H-COVER-ACYCLIC.md) | INV | CERTIFIED |
| [certificates/RD-P13I-COVER-SPANNING.md](certificates/RD-P13I-COVER-SPANNING.md) | INV | CERTIFIED |
| [certificates/RD-P13J-REQUIRED-FIRST-START.md](certificates/RD-P13J-REQUIRED-FIRST-START.md) | O7 | CERTIFIED |
| [certificates/RD-P13K-PORT-PROJECTION-DEDUP.md](certificates/RD-P13K-PORT-PROJECTION-DEDUP.md) | SUB / DIRECT | CERTIFIED |
| [certificates/RD-P14-SYMBOL-RELABEL-QUOTIENT.md](certificates/RD-P14-SYMBOL-RELABEL-QUOTIENT.md) | O7 | CERTIFIED |
| [certificates/RD-P15-EARLY-SUCCESS.md](certificates/RD-P15-EARLY-SUCCESS.md) | DIRECT | CERTIFIED |
| [certificates/RD-P17-S2-PORT-ONLY-RELAXATION.md](certificates/RD-P17-S2-PORT-ONLY-RELAXATION.md) | DIRECT / SUB | CERTIFIED |
| [certificates/RD-P18-JOB-SHARD-COVER.md](certificates/RD-P18-JOB-SHARD-COVER.md) | DIRECT | CERTIFIED |
| [certificates/S7-P10A-QUERY-WEIGHT-FILTERS.md](certificates/S7-P10A-QUERY-WEIGHT-FILTERS.md) | INV | CERTIFIED |
| [certificates/S7-P10B-EMPTY-REGION-IDENTITY.md](certificates/S7-P10B-EMPTY-REGION-IDENTITY.md) | DIRECT | CERTIFIED |
| [certificates/S7-P11A-FULL-KERNEL-ENUMERATION.md](certificates/S7-P11A-FULL-KERNEL-ENUMERATION.md) | DIRECT | CERTIFIED |
| [certificates/S7-P11B-FULL-SUPPORT-DISJOINT.md](certificates/S7-P11B-FULL-SUPPORT-DISJOINT.md) | INV | CERTIFIED |
| [certificates/S7-P12-QUERY-CACHE.md](certificates/S7-P12-QUERY-CACHE.md) | SUB | CERTIFIED |
| [certificates/S7-P13-FULL-DEFICIENT-R1.md](certificates/S7-P13-FULL-DEFICIENT-R1.md) | INV | CERTIFIED |
| [certificates/S7-P14-DEFICIENT-FULL-R1.md](certificates/S7-P14-DEFICIENT-FULL-R1.md) | INV | CERTIFIED |
| [certificates/S7-P15-SHARD-COVER.md](certificates/S7-P15-SHARD-COVER.md) | DIRECT | CERTIFIED |
| [certificates/S7-P16-ONECOLOUR-CAPACITY.md](certificates/S7-P16-ONECOLOUR-CAPACITY.md) | BND | CERTIFIED |
| [certificates/S8-P17A-QUERY-WEIGHT-FILTERS.md](certificates/S8-P17A-QUERY-WEIGHT-FILTERS.md) | INV | CERTIFIED |
| [certificates/S8-P17B-EMPTY-REGION-IDENTITY.md](certificates/S8-P17B-EMPTY-REGION-IDENTITY.md) | DIRECT | CERTIFIED |
| [certificates/S8-P17C-FULL-SUPPORT-DISJOINT.md](certificates/S8-P17C-FULL-SUPPORT-DISJOINT.md) | INV | CERTIFIED |
| [certificates/S8-P17D-QUERY-CACHE.md](certificates/S8-P17D-QUERY-CACHE.md) | SUB | CERTIFIED |
| [certificates/S8-P18A-CLEAN-FULL-DISJOINT.md](certificates/S8-P18A-CLEAN-FULL-DISJOINT.md) | INV | CERTIFIED |
| [certificates/S8-P18B-ONEHOLE-OMEGA.md](certificates/S8-P18B-ONEHOLE-OMEGA.md) | INV | CERTIFIED |
| [certificates/S8-P19A-ONECOLOUR-CAPACITY.md](certificates/S8-P19A-ONECOLOUR-CAPACITY.md) | BND | CERTIFIED |
| [certificates/S8-P19B-TWOCOLOUR-DEFICIENCY-CAPACITY.md](certificates/S8-P19B-TWOCOLOUR-DEFICIENCY-CAPACITY.md) | BND | CERTIFIED |
| [certificates/S8-P20-SHARD-COVER.md](certificates/S8-P20-SHARD-COVER.md) | DIRECT | CERTIFIED |
| [certificates/P3-L3-S10-BUNDLED-TWO-PATH-COVER.md](certificates/P3-L3-S10-BUNDLED-TWO-PATH-COVER.md) | INDEX | INDEX |
| [certificates/P3-L3-S9-FULL-TREE-EXPANSION.md](certificates/P3-L3-S9-FULL-TREE-EXPANSION.md) | INDEX | INDEX |
| [certificates/RD-P04-KERNEL-INCIDENCE-RESOURCE.md](certificates/RD-P04-KERNEL-INCIDENCE-RESOURCE.md) | INV / BND | INDEX |
| [certificates/RD-P13-ONEHOLE-PORT-PROJECTION.md](certificates/RD-P13-ONEHOLE-PORT-PROJECTION.md) | INV / BND / SUB / DIRECT / O7 | INDEX |
| [certificates/RD-P16-GENERAL-KERNEL-SHARED.md](certificates/RD-P16-GENERAL-KERNEL-SHARED.md) | scope transfer for INV / BND / SUB / O7 | INDEX |

## Mechanical build result

```json
{"certificate_documents": 208, "verdict_counts": {"CERTIFIED": 190, "FAILED": 6, "INDEX": 5, "INSUFFICIENT": 7}}
```
