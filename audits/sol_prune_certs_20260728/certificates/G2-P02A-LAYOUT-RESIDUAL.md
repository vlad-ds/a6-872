# PRUNE CERTIFICATE — G2-P02A-LAYOUT-RESIDUAL

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** S7/S8 one- and two-colour exact clean-layout enumeration.

## Site and predicate

S7 `s7_j2_geometry.py:24-45,59-67`; S8 `s8_j2_geometry.py:24-45,59-67`. At recursion end retain iff `remaining_deficiency == 0 && remaining_component_count == 0`. Loops enumerate `b=0..remaining_deficiency` inclusively and every allowed `(b,L)` with `L<=remaining_component_count`.

## Carrier schema and downstream reads

Carrier: `(slot_index, remaining_deficiency, remaining_component_count, ordered_prefix, ordered_modes)`. Each prefix entry is `(B,L)`. Downstream case builders read every slot position, `(B,L)`, mode, pattern, and deficiency allocation.

## Corrected-schema proof

Initialization uses exact cell totals. Expansion subtracts exactly the chosen `B,L`; nonnegative guards preserve the residual invariant. The terminal predicate is equality, not a bound: any nonzero residual cannot be a complete layout, while every zero residual is emitted. Acceptance consumes only complete layouts. Enumeration order changes output order only.

**Four obligations:** initialization and expansion closure are the exact residual
recurrence; prune preservation follows because a nonzero terminal residual has
no completion; acceptance is exactly the zero-residual condition.

## Evidence

Frozen independent geometry recomputation gives S7 counts `2475,255,255,1,2` for the nonzero allocations and S8 `675,15,15`; see each release's `verify_release.py:7-12` or `run_all.py:15-35`.
