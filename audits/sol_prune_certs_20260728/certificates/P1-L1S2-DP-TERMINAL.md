# PRUNE CERTIFICATE — P1-L1S2-DP-TERMINAL

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, owner beta-one DP

## Site and predicate

`solb/l1_euler_dp_certificate_j3_cpp.cpp`, `prove`, lines 311–353. A state
with no successor is counted only as a dead end. Acceptance is tested only at
the exact final layer and requires:

```text
unchosen_component_mask == 0
remaining_extra == 0
residual_count == 0
```

The final current port is free because the searched object is a chronological
path, not a cycle requiring a return seam.

## Carrier and downstream reads

Carrier is the full normalized state plus `block_count` and derived layer
`block_count-popcount(unchosen)-remaining-residual_count`. Downstream reads
only `accepting_states` to set SAT versus UNSAT and writes complete per-layer
receipts.

## Four obligations

1. Initialization: every first exposed edge enters layer one.
2. Expansion: each successor consumes exactly one exposed block edge; the
   code asserts layer increases by one.
3. Prune: a dead state has no legal residual seam and no unused component
   choice at its current port, hence no completion.
4. Acceptance: the three zeros are exactly exhaustion of components, split
   budget, and unresolved exposed edges. Every accepting DP route is counted.

The independent layered engine tests the same predicate at lines 489–500.
