# L3 prune-certificate inventory fragment

Audit scope: priority group 3, exact l3 residual/kernel paths supporting
`cellclass:d4-l3-s5-j1` through `s8-j1`, `cellclass:d4-l3-s9`, and
`cellclass:d4-l3-support` (s10/s11 as applicable).

**Family verdict:** CERTIFIED. No failed or insufficient production prune was
found, so no l3 family STOP was triggered.

## Certificate inventory

| Certificate | Production site | Scope | Category | Verdict |
|---|---|---|---|---|
| `certificates/P3-L3-GENERATOR-FROZEN-STATE-DEDUP.md` | `general_kernel_generator.py:219-221,271-283` | s5–s8 | SUB | CERTIFIED |
| `certificates/P3-L3-GENERATOR-RESOURCE-FEASIBILITY.md` | `general_kernel_generator.py:178-190,217,279-280` | s5–s8 | BND | CERTIFIED |
| `certificates/P3-L3-GENERATOR-SUBSET-DEFICIENCY.md` | `general_kernel_generator.py:119-143` | s5–s8 | DIRECT/SUB | CERTIFIED |
| `certificates/P3-L3-GENERATOR-ROOT-CONSTRAINTS.md` | `general_kernel_generator.py:157-175,205-207` | s5–s8 | DIRECT | CERTIFIED |
| `certificates/P3-L3-GENERATOR-TERMINAL-CONSTRAINTS.md` | `general_kernel_generator.py:223-233` | s5–s8 | DIRECT/INV | CERTIFIED |
| `certificates/P3-L3-GENERATOR-EXPANSION-ELIGIBILITY.md` | `general_kernel_generator.py:251-267` | s5–s8 | DIRECT | CERTIFIED |
| `certificates/P3-L3-GENERATOR-CONNECTED-ATTACHMENT.md` | `general_kernel_generator.py:268-280` | s5–s8 | INV/DIRECT | CERTIFIED |
| `certificates/P3-L3-GENERATOR-CANONICAL-ROOT-QUOTIENT.md` | `general_kernel_generator.py:205-215,232-235,256-257` | generator; inactive s5–s8 | O7 | CERTIFIED |
| `certificates/P3-L3-GENERATOR-FINAL-EDGE-DEDUP.md` | `general_kernel_generator.py:204,234-248` | s5–s8 | SUB | CERTIFIED |
| `certificates/P3-L3-GENERATOR-EMPTY-FRONTIER-STOP.md` | `general_kernel_generator.py:281-283` | s5–s8 | DIRECT | CERTIFIED |
| `certificates/P3-L3-ENGINE-ALLOWED-LOOP-BOUND.md` | `solb5_l3_residual_engine.py:739-746` | s5–s8 | BND/DIRECT | CERTIFIED |
| `certificates/P3-L3-ENGINE-LOOP-CAP.md` | `solb5_l3_residual_engine.py:749-773,843` | s5–s8 | BND | CERTIFIED |
| `certificates/P3-L3-ENGINE-STRUCTURAL-CACHE.md` | `solb5_l3_residual_engine.py:173-182,843-869` | s5–s8 | SUB | CERTIFIED |
| `certificates/P3-L3-ENGINE-COVER-CACHE.md` | `solb5_l3_residual_engine.py:806-827,847,884-903` | s5–s8 | SUB | CERTIFIED |
| `certificates/P3-L3-ENGINE-PATH-LABEL-QUOTIENT.md` | `solb5_l3_residual_engine.py:875-926` | s5–s8 | O7/DIRECT | CERTIFIED |
| `certificates/P3-L3-METRIC-LINK-COUNT-BOUND.md` | `solb4_metric_path_covers.py:208-213,249-259` | s5–s9 | BND | CERTIFIED |
| `certificates/P3-L3-METRIC-PATH-INVARIANTS.md` | `solb4_metric_path_covers.py:257-314` | s5–s9 | INV/DIRECT | CERTIFIED |
| `certificates/P3-L3-METRIC-COVER-DEDUP-QUOTIENT.md` | `solb4_metric_path_covers.py:222-229,290-317` | s5–s9 | SUB/O7 | CERTIFIED |
| `certificates/P3-L3-METRIC-TRANSITION-TARGET-DEDUP.md` | `solb4_metric_path_covers.py:152-160` | s5–s9 | SUB | CERTIFIED |
| `certificates/P3-L3-S9-R0-BOUNDARY-GATE.md` | `solb4_l3_s9_engine.py:391-398` | s9 | DIRECT | CERTIFIED |
| `certificates/P3-L3-S9-R01-DISJOINTNESS.md` | `solb4_l3_s9_engine.py:400-407` | s9 | INV | CERTIFIED |
| `certificates/P3-L3-S9-NONEMPTY-MIDDLE-INVARIANT.md` | `solb4_l3_s9_engine.py:409-414` | s9 | INV | CERTIFIED |
| `certificates/P3-L3-S9-A2-BOUNDARY-GATE.md` | `solb4_l3_s9_engine.py:419-432` | s9 | DIRECT | CERTIFIED |
| `certificates/P3-L3-S9-R2-DISJOINT-BOUNDARY-GATES.md` | `solb4_l3_s9_engine.py:435-448` | s9 | INV/DIRECT | CERTIFIED |
| `certificates/P3-L3-S9-CONFLICT-COST-BOUND.md` | `solb4_l3_s9_engine.py:442-455` | s9 | BND | CERTIFIED |
| `certificates/P3-L3-S9-FULL-TREE-EXPANSION.md` | explicit index for `solb4_l3_s9_engine.py:528-583` | s9 | INDEX | CERTIFIED |
| `certificates/P3-L3-S9-ELIGIBLE-ROOT-REQUIRED-GATE.md` | `solb4_l3_s9_engine.py:528-539` | s9 | DIRECT/INV | CERTIFIED |
| `certificates/P3-L3-S9-REQUIRED-LOOP-OUTPUT-GATE.md` | `solb4_l3_s9_engine.py:547-556` | s9 | DIRECT/INV | CERTIFIED |
| `certificates/P3-L3-S9-TEN-LOOP-CAP.md` | `solb4_l3_s9_engine.py:547,557-558` | s9 | BND | CERTIFIED |
| `certificates/P3-L3-S9-USED-LOOP-SKIP.md` | `solb4_l3_s9_engine.py:560-564` | s9 | INV/DIRECT | CERTIFIED |
| `certificates/P3-L3-S9-UNIQUE-ATTACHMENT-GATE.md` | `solb4_l3_s9_engine.py:565-572` | s9 | INV | CERTIFIED |
| `certificates/P3-L3-S9-FRONTIER-STATE-DEDUP.md` | `solb4_l3_s9_engine.py:560,568-575` | s9 | SUB | CERTIFIED |
| `certificates/P3-L3-S9-R2-CACHES.md` | `solb4_l3_s9_engine.py:718-807` | s9 | SUB | CERTIFIED |
| `certificates/P3-L3-S9-R2-ELIGIBLE-FULL-LOOPS.md` | `solb4_l3_s9_engine.py:753-763` | s9 | DIRECT | CERTIFIED |
| `certificates/P3-L3-S9-R2-PORT-GATES.md` | `solb4_l3_s9_engine.py:747-751,811-849` | s9 | DIRECT | CERTIFIED |
| `certificates/P3-L3-SUPPORT-MANDATORY-BOUNDARY-CONFLICT.md` | `l3_s11_s10_support_certificate.py:128-165` | s10/s11 | DIRECT/INV | CERTIFIED |
| `certificates/P3-L3-S11-PARTIAL-CONFLICT-BOUND.md` | `s11_arbitrary_port_zero.py:10-30` | s11 d1/d2 | BND | CERTIFIED |
| `certificates/P3-L3-S10-SUPPORT-CANDIDATE-COST-GATE.md` | `arbitrary_port_support_collect.py:11-33` | s10 d1 | BND/DIRECT | CERTIFIED |
| `certificates/P3-L3-S10-ONE-HOLE-TREE-DEDUP.md` | `s10_exact_kernel_search.py:18-30` | s10 d1 | SUB | CERTIFIED |
| `certificates/P3-L3-S10-ONE-HOLE-FEASIBILITY.md` | `s10_exact_kernel_search.py:18-51` | s10 d1 | INV/BND/DIRECT | CERTIFIED |
| `certificates/P3-L3-S10-COMPONENT-SEEN-DEDUP.md` | `s10_exact_kernel_search.py:43,51-55` | s10 d1 | SUB | CERTIFIED |
| `certificates/P3-L3-S10-FIXED-PORT-AND-WITNESS-STOP.md` | `s10_exact_kernel_search.py:56-79` | s10 d1 | DIRECT | CERTIFIED |
| `certificates/P3-L3-S10-BUNDLED-TWO-PATH-COVER.md` | explicit index for `three_chain_delta3_certificates.py:70-149` | s10 d1 | INDEX | CERTIFIED |
| `certificates/P3-L3-S10-ADJACENCY-TARGET-DEDUP.md` | `three_chain_delta3_certificates.py:70-86` | s10 d1 | SUB | CERTIFIED |
| `certificates/P3-L3-S10-LINK-COUNT-REACHABILITY-BOUND.md` | `three_chain_delta3_certificates.py:115-118` | s10 d1 | BND | CERTIFIED |
| `certificates/P3-L3-S10-EXACT-LINK-COUNT-GATE.md` | `three_chain_delta3_certificates.py:119-121` | s10 d1 | DIRECT/BND | CERTIFIED |
| `certificates/P3-L3-S10-CYCLE-REJECTION.md` | `three_chain_delta3_certificates.py:101-113,119-121` | s10 d1 | INV | CERTIFIED |
| `certificates/P3-L3-S10-TWO-START-GATE.md` | `three_chain_delta3_certificates.py:122-124` | s10 d1 | INV/DIRECT | CERTIFIED |
| `certificates/P3-L3-S10-REPEATED-VERTEX-GATE.md` | `three_chain_delta3_certificates.py:125-131` | s10 d1 | INV | CERTIFIED |
| `certificates/P3-L3-S10-COMPLETE-VERTEX-COVER-GATE.md` | `three_chain_delta3_certificates.py:132-136` | s10 d1 | INV/DIRECT | CERTIFIED |
| `certificates/P3-L3-S10-INDEGREE-ONE-GATE.md` | `three_chain_delta3_certificates.py:140-145` | s10 d1 | INV | CERTIFIED |
| `certificates/P3-L3-S10-PATH-LABEL-QUOTIENT.md` | `three_chain_delta3_certificates.py:135` | s10 d1 | O7 | CERTIFIED, O7 |
| `certificates/P3-L3-S10-COVER-RECORD-DEDUP.md` | `three_chain_delta3_certificates.py:99,135` | s10 d1 | SUB | CERTIFIED |

## Non-semantic truncations and integrity guards

- `solb5_l3_residual_engine.py:934-943` caps diagnostic samples at three.
- `solb5_l3_residual_engine.py:990-1000` caps the diagnostic survivor list at
  twenty.
- Input-manifest, hash, schema, duplicate-output assertions, and checkpoint
  contiguity checks fail closed; they are integrity guards, not mathematical
  prune carriers.

None changes counts, retained semantic states, verdicts, or the exact
checkpoint frontier, so no prune certificate is required for them.

## Receipt boundary

`audits/kernel_generator_conformance_20260728` is a genuine independent but
bounded conformance receipt for the frozen general generator:

- exact production source hash
  `95af13d90374c627e5b78ae1beca44ee010847baeb21f03656bc85d6fc39164b`;
- 10,219,660 raw assignments;
- 423 exact beta/delta strata;
- zero independent-only and production-only edge masks;
- negative control missing 3,456 kernels.

It does not independently certify the full 144-loop production universe,
engine allowed-loop bound, `s+1` cap, caches, metric DFS, s9 legacy engine, or
s10 bespoke one-hole generator. Their certificates use universal
program-point proofs.

The s10 output
`ZERO candidates=5300 ... components=1279816, fixed_covers=43268` and
`ROOTED_TREE_COMPLETENESS.md` are production census/provenance and written
specification, respectively. They are not an independent conformance receipt.
