# PRUNE CERTIFICATE — P3-L3-GENERATOR-FINAL-EDGE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity

- Source/function: `general_kernel_generator.py::enumerate_kernels`
- Lines: 204 and 234–248
- Predicate: discard a terminal state if its exact `edge_mask` is already in
  `final_seen`

At this terminal site there is no future expansion. `edge_mask` uniquely
determines selected incidences, loop/class masks, edge count, beta, delta, and
the canonical minimum root. In s5–s8 there is additionally one fixed root.
The emitted schema is `KernelRecord(root_loop,loop_mask,class_mask,edge_mask,
loop_count,edge_count,beta,delta)`.

## Four obligations

1. **Initialization:** every admissible root history enters the exact search.
2. **Expansion closure:** established by the generator state certificate.
3. **Prune preservation:** the previously retained equal edge mask has exactly
   the same terminal downstream language.
4. **Acceptance:** cover enumeration reads only the selected edge set and
   loop count; both are equal.

There is no semantic tie. First-discovered order can choose the emitted
history, but not its record content or acceptance. This composes with
same-depth state dedup because both relations preserve exact edge masks.
The independent conformance receipt compared final edge-mask sets directly
and observed zero two-sided differences.

