# PRUNE CERTIFICATE — P1-J3-CASE-RESOURCE

**Verdict:** CERTIFIED  
**Category:** DIRECT / BND  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, `T^3S^2` and `T^2S^3`
case/layout production

## Identity and implementation order

Source:
`s1_j3_x0_complete_release/src/generate_two_shape_cases.py`, `layouts`,
lines 26–36, and `build`, lines 41–56. For each ordered word, slot recursion
tries the explicit empty sentinel `-1` first, then budgets ascending, then
declarative category order. It takes a nonempty category only if
`length<=remaining_N`; at the final slot it emits only when both remaining
deficiency and component count equal zero.

## Full state and downstream reads

Incoming layout state is
`(shape,dt,ds,ordered pattern,modes,slot,remaining_D,remaining_N,ordered cat[])`.
Each category has exact `(B,L,mode)` and packed
`Rec{start,exit,c0,c1,l0,l1,l2}`. The consumer reads both deficiencies, the
entire pattern, every chronological slot including `-1`, all category
strata, every record endpoint/mask, and immutable W3/relabeling tables.

## Bound/direct proof

The recurrence subtracts exact nonnegative category budget and length. A
suffix is feasible iff some explicit empty or nonempty choice reaches exact
zero at the declared number of slots. `length>remaining_N` cannot be refunded;
an end state with nonzero resources cannot be an exact layout.

1. **Initialization:** every word and deficiency pair enters with exact cell
   totals.
2. **Expansion closure:** every next chronological slot choice, including
   empty, is enumerated.
3. **Prune preservation:** every dropped branch overspends a monotone resource
   or cannot meet exact terminal totals.
4. **Acceptance:** every exact ordered layout is written with all slot
   positions preserved.

No compacting map follows: empty positions remain literal `-1`, avoiding the
S4 failure. The strict test is `length<=remaining_N`; equality stays live.

## Independent evidence

`receipts/check_s1_j3_prune_universes.py --check` independently solves the
same exact resource equations over a declaratively specified 125-category
universe without importing this producer. It reproduces every per-deficiency
layout-row count in the expected receipt. The site is certified.
