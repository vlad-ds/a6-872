# Risk-D packed-catalogue and twocolour prune inventory fragment

Date: 2026-07-28

## Verdict

**No failed or insufficient certificate was found in this assigned subset.**
The six owner rows below are locally certified for the inventoried production
prune sites:

- `cellclass:d4-l2s1j2-metric`
- `cellclass:d4-l2s2j2-column-end`
- `cellclass:d4-s1j2-twocolour`
- `cellclass:d4-s2j2-twocolour`
- `cellclass:d4-s3j2-twocolour`
- `cellclass:d4-s4j2-twocolour`

This is local obligation-3 evidence under the corrected program-point
relation. It does not close the campaign-wide initialization, expansion, and
acceptance simulation or open O5/`gap:continuation-abstraction`.

## Inventory

There are 34 locally owned per-prune certificates with verdict CERTIFIED,
three explicit index files, and nine existing per-prune general-generator
certificates transferred by exact source hash. No downgrade occurred.

| ID | Certificate path | Production site | Scope | Verdict |
|---|---|---|---|---|
| RD-P01 | `certificates/RD-P01-CLEAN-LAYOUT-RESOURCE.md` | exact clean layout resource recursion | all six | CERTIFIED |
| RD-P02 | `certificates/RD-P02-CLEAN-CHAIN-EXPANSION.md` | clean macro budget, depth, disjointness | all six | CERTIFIED |
| RD-P03 | `certificates/RD-P03-ENDPOINT-FOURFULL.md` | anomaly-adjacent four-full endpoint filter | all six | CERTIFIED |
| RD-P04 | `certificates/RD-P04-KERNEL-INCIDENCE-RESOURCE.md` | index for eight distinct kernel/path-cover predicates | l2 s1/s2; twocolour s1/s2 | INDEX |
| RD-P05 | `certificates/RD-P05-KERNEL-SIGNATURE-DEDUP.md` | full-signature kernel dedup and path order | exact kernel catalogues | CERTIFIED |
| RD-P06 | `certificates/RD-P06-WEIGHT-EMPTY-REGION.md` | exact seam queries and empty direct seams | all six | CERTIFIED |
| RD-P07 | `certificates/RD-P07-SUPPORT-DISJOINTNESS.md` | class/loop support disjointness before union | all six | CERTIFIED |
| RD-P08 | `certificates/RD-P08-QUERY-CACHE.md` | exact full-vector query-cache substitution | all six | CERTIFIED |
| RD-P09 | `certificates/RD-P09-TERMINAL-COMPLETION.md` | exact terminal masks and hidden completion | l2 s1/s2; twocolour s1 | CERTIFIED |
| RD-P10 | `certificates/RD-P10-SUFFIX-MASK-DEDUP.md` | completed suffix dedup on five masks | twocolour s2 | CERTIFIED |
| RD-P11 | `certificates/RD-P11-FULL-BOUNDARY-OBLIGATION.md` | mandatory full boundary-loop support | twocolour s2/s3/s4 | CERTIFIED |
| RD-P12 | `certificates/RD-P12-ONEHOLE-OMEGA.md` | one-hole omega bound and mandatory starts | twocolour s3/s4 | CERTIFIED |
| RD-P13 | `certificates/RD-P13-ONEHOLE-PORT-PROJECTION.md` | index for eleven one-hole catalogue predicates | twocolour s3/s4 | INDEX |
| RD-P14 | `certificates/RD-P14-SYMBOL-RELABEL-QUOTIENT.md` | symbol-relabel normalization quotient | all six | CERTIFIED |
| RD-P15 | `certificates/RD-P15-EARLY-SUCCESS.md` | accepted-witness-only early success | all six | CERTIFIED |
| RD-P16 | `certificates/RD-P16-GENERAL-KERNEL-SHARED.md` | hash-bound scope-transfer index | twocolour s2/s3/s4 | INDEX |
| RD-P17 | `certificates/RD-P17-S2-PORT-ONLY-RELAXATION.md` | deficient port-only relaxation | twocolour s2 | CERTIFIED |
| RD-P18 | `certificates/RD-P18-JOB-SHARD-COVER.md` | exact job partition and fail-closed aggregation | all six | CERTIFIED |

## Split RD-P04 sites

| ID | Certificate path | Predicate | Verdict |
|---|---|---|---|
| RD-P04A | `certificates/RD-P04A-LOOP-PAIR-ADMISSIBILITY.md` | S1 loop-pair intersection stratum | CERTIFIED |
| RD-P04B | `certificates/RD-P04B-INCIDENCE-CARDINALITY.md` | exact selected-incidence cardinality | CERTIFIED |
| RD-P04C | `certificates/RD-P04C-CONNECTED-INCIDENCE-TREE.md` | connected beta-zero incidence tree | CERTIFIED |
| RD-P04D | `certificates/RD-P04D-PATH-LINK-COUNT.md` | exact path-cover link count | CERTIFIED |
| RD-P04E | `certificates/RD-P04E-PATH-INDEGREE.md` | target indegree at most one | CERTIFIED |
| RD-P04F | `certificates/RD-P04F-PATH-ACYCLIC.md` | directed-cover acyclicity | CERTIFIED |
| RD-P04G | `certificates/RD-P04G-PATH-START-COUNT.md` | exact path-start count | CERTIFIED |
| RD-P04H | `certificates/RD-P04H-PATH-SPANNING.md` | complete selected-incidence coverage | CERTIFIED |

## Split RD-P13 sites

| ID | Certificate path | Predicate | Verdict |
|---|---|---|---|
| RD-P13A | `certificates/RD-P13A-REQUIRED-LOOP-DEFECT.md` | normalized required-loop/defect slice | CERTIFIED |
| RD-P13B | `certificates/RD-P13B-REQUIRED-INCIDENCE.md` | required selected incidence | CERTIFIED |
| RD-P13C | `certificates/RD-P13C-CONNECTED-LOOP-ATTACHMENT.md` | exactly-one-class loop attachment | CERTIFIED |
| RD-P13D | `certificates/RD-P13D-LOOP-STATE-DEDUP.md` | exact full-state loop-mask dedup | CERTIFIED |
| RD-P13E | `certificates/RD-P13E-TRANSITION-OCCUPANCY.md` | incoming/outgoing occupancy | CERTIFIED |
| RD-P13F | `certificates/RD-P13F-TWO-PATH-EDGE-COUNT.md` | exact two-path link count | CERTIFIED |
| RD-P13G | `certificates/RD-P13G-TWO-STARTS.md` | exactly two starts | CERTIFIED |
| RD-P13H | `certificates/RD-P13H-COVER-ACYCLIC.md` | cover acyclicity | CERTIFIED |
| RD-P13I | `certificates/RD-P13I-COVER-SPANNING.md` | full incidence coverage | CERTIFIED |
| RD-P13J | `certificates/RD-P13J-REQUIRED-FIRST-START.md` | normalized first start | CERTIFIED |
| RD-P13K | `certificates/RD-P13K-PORT-PROJECTION-DEDUP.md` | exact port-triple dedup and safe support erasure | CERTIFIED |

## RD-P16 hash-bound transfers

The exact s2/s3/s4 source hash transfers these nine existing per-prune
certificates:

- `certificates/P3-L3-GENERATOR-ROOT-CONSTRAINTS.md`
- `certificates/P3-L3-GENERATOR-SUBSET-DEFICIENCY.md`
- `certificates/P3-L3-GENERATOR-RESOURCE-FEASIBILITY.md`
- `certificates/P3-L3-GENERATOR-CONNECTED-ATTACHMENT.md`
- `certificates/P3-L3-GENERATOR-CANONICAL-ROOT-QUOTIENT.md`
- `certificates/P3-L3-GENERATOR-FROZEN-STATE-DEDUP.md`
- `certificates/P3-L3-GENERATOR-TERMINAL-CONSTRAINTS.md`
- `certificates/P3-L3-GENERATOR-FINAL-EDGE-DEDUP.md`
- `certificates/P3-L3-GENERATOR-EMPTY-FRONTIER-STOP.md`

No production dominance or antichain pass exists beyond the exact-language
deduplications listed above.

## Full interface schemas

The inspected program-point interfaces are:

1. Clean record:
   `(B,L,mode,start,exit,class_mask[120],loop_mask[144])`.
2. Component kernel:
   exact `(loop_count,path_count,deficiency)`, ordered path ports, and both
   exact masks.
3. Positional case/layout:
   ordered anomaly word, component deficiencies, unique W4 location, and one
   empty/direct or exact-category descriptor per chronological region.
4. Join state:
   case/region index, ordered current anomaly occurrence, external endpoints,
   accumulated masks, exact full/one-hole boundary obligations, and any
   remaining hidden-loop count.

Every downstream dynamic read in the cited engines is represented in the
relevant certificate. Raw macro/kernel construction history is erased only
after exact downstream state is formed, or in an explicitly support-free
relaxation that enlarges the candidate set.

## Composition and order

Production order is layout resource generation, clean-chain generation,
endpoint filter, kernel generation/normalization, positional seam queries,
support union, mandatory anomaly checks, and terminal completion. Each
certificate states its incoming invariant and is stable under the installed
earlier steps. Caches and dedups use final-kept same-site records. The s2 x1
`suffixQ` projected dedup occurs after the suffix endpoints are fully
consumed; its sole downstream read is the five support masks.

The earlier s2 x1 port projection is separately certified as a deliberate
support-free relaxation: it enlarges the deficient candidate language and
cannot manufacture a false zero.

## Existing independent evidence used

- `audits/sol_gaps_task_b_20260728/task_b_equivariance_receipt.json`
  independently checks the full 720-symbol action.
- `audits/kernel_generator_conformance_20260728/` checks the byte-identical
  general-kernel implementation.
- `finding:residual-replay-r1` regenerated the l2 s1/s2 production
  catalogues and cases from source.

No new finite receipt was necessary for the local predicates: their
certificates are exact invariant, bound, equality, or relaxation arguments.
No engine under test was used to define an audit universe.

## Non-production and out-of-family findings

The s2 l2 archive's local `build_component_kernels.cpp` loop stops at
`T2_d3`, while later matrices use higher deficiencies. In the actual release
driver those files are replaced by the complete `export_metric_kernels.py`
output before consumption, and the replay independently reconstructed the
high-deficiency files. The short local builder is therefore not a
production-path prune for this owner, but it must not be reused standalone.

The confirmed frozen S3/S4 defects elsewhere in the `(2,2) j=2` column are
different producers and were not generalized to these positional twocolour
engines. The cited s1-s4 twocolour sources retain empty regions explicitly.

## Ledger edit specification for this fragment

Sol-A should add one row such as `cert:riskd-twocolour-prunes-20260728`,
tier `L`, statement:

> Corrected-schema per-site certificates for the packed l2 s1/s2 and
> separator-bearing s1-s4 twocolour production prunes; SUB/INV/BND/DIRECT
> locally certified, symbol quotients marked O7; no global O5 closure.

Add dependency edges from the six owner rows listed above to that certificate
row. The row should depend on `finding:residual-replay-r1`, the task-B
equivariance receipt, and the kernel conformance receipt. **Tier consequence:
no promotion.** Existing enumeration tiers remain as recorded, while
effective trust remains capped by the open continuation/O5 dependency. This
certificate row should not be used to remove
`gap:continuation-abstraction`.
