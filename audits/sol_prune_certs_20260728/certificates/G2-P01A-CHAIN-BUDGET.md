# PRUNE CERTIFICATE — G2-P01A-CHAIN-BUDGET

**Verdict:** CERTIFIED  
**Category:** INV  
**Owner/scope:** `cellclass:d4-l2j2-column`; S7 `(2,2,7,3,2,0)` and S8 `(2,2,8,2,2,0)` clean-chain production.

## Site and predicate

- S7/S8 common source: `five_hole_j1_obstruction.py`, `chain_templates`, lines 69–86.
- Dependency source: `two_three_hole_maxsplit_obstruction.py`, `enumerate_prefixes`, lines 65–75.
- Predicate: reject an extension exactly when `spent + macro.q > budget`; equality is retained. Iteration is DFS in macro-adjacency order.

## Carrier schema and downstream reads

Incoming carrier: `(current_macro_id, ordered_path, used_class_mask/set, used_loop_set, spent_deficiency, budget)`. A macro has `(z,q,start,exit,I,O,support,loop)`. Downstream record construction and layout search read the ordered path, every `q`, endpoints, support, and loop.

## Corrected-schema proof

Initialization has `spent=q<=budget`. Expansion adds the selected macro's exact `q`. Closure holds because deficiency is additive and nonnegative. Prune preservation is universal: every completion of a carrier with `spent+q>budget` exceeds the exact budget; no tie or ordering assumption is used. Acceptance requires exact spent budget later, so no accepted carrier is removed. The invariant is established before every later support or endpoint filter.

## Evidence

The independent finite dependency checker enumerates all 3,600 normalized macros from the 720-permutation universe and recomputes the exact tables in `two_three_hole_maxsplit_obstruction_output.json`. The universe is specified by all permutations, not by the production frontier.

