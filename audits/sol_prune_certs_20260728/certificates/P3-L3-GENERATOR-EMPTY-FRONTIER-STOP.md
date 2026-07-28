# PRUNE CERTIFICATE — P3-L3-GENERATOR-EMPTY-FRONTIER-STOP

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity and predicate

- Source/function: `general_kernel_generator.py::enumerate_kernels`
- Lines: 281–283
- Predicate: before target depth, break when `next_levels` is the empty set

The incoming frontier is `set[_State]`; every state contains root, loop,
class, edge, beta, and delta. The immediately preceding nested loops have
exhausted every state, every unused allowed loop, and every admissible
incidence subset. There is no tie or order-sensitive test.

## Four obligations

1. **Initialization:** the root frontier is complete.
2. **Expansion closure:** the preceding loop constructs the complete next
   frontier modulo certified exact-state SUB.
3. **Prune preservation:** an empty frontier has no carrier and therefore no
   continuation language.
4. **Acceptance:** target-depth acceptance cannot be reached without an
   intermediate state at every depth.

The stop composes only after the exact expansion loop, so no later stage is
expected to recreate a state. Finite conformance cases included zero-count
strata and found no missing final masks; this is bounded independent evidence.
The logical certificate is the exact empty-frontier implication.
