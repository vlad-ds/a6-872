# PRUNE CERTIFICATE — P1-L1S2-DP-STATE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, owner beta-one DP

## Sites and exact state identity

`solb/l1_euler_dp_certificate_j3_cpp.cpp`:

- `normalize_residual`, lines 228–235, sorts the live residual edge multiset
  and zeros unused slots;
- `initial_states`, lines 242–256, deduplicates normalized full states in an
  `unordered_set<State,StateHash>`;
- `successors`, lines 288–290, sorts by `StateLess` and erases exact equals;
- `prove`, lines 311–334, expands a full state once via
  `unordered_set<State,StateHash> seen`.

The exact semantic state is
`(current,unchosen_component_mask,remaining_extra,residual_count,sorted live
residual edge multiset)`. `State::operator==` compares every stored field;
normalization makes unused slots zero. Hash equality alone never substitutes
states.

## Downstream reads and obligations

Downstream successor and terminal code reads exactly those fields and no
history.

1. Initialization: every possible first component-edge choice produces a
   normalized state.
2. Expansion: both transition kinds preserve the full state schema.
3. Prune: every removed state is exactly equal to a final-kept same-site
   normalized state.
4. Acceptance: equal states have identical available choices, residual
   consumptions, resource evolution, and terminal predicate.

The separate layered implementation in
`solb/solb5_l1_euler_independent.cpp`, lines 396–501, independently uses the
same full semantic state and agrees on all 13,424 beta-one identities.
