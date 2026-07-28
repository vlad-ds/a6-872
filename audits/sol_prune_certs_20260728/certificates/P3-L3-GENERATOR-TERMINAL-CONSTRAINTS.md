# PRUNE CERTIFICATE — P3-L3-GENERATOR-TERMINAL-CONSTRAINTS

**Verdict:** CERTIFIED  
**Category:** DIRECT / INV  
**Scope:** l3 s5–s8 general generator

## Identity and predicate

- Source/function: `general_kernel_generator.py::enumerate_kernels`
- Lines: 223–233
- Carrier: full `_State(root,loop_mask,class_mask,edge_mask,beta,delta)` at
  exact target depth
- Predicate: require exact beta and delta, every required loop and incidence,
  and—if enabled—the canonical minimum root

Every field is retained in the emitted `KernelRecord`; no lossy projection,
score, or order tie occurs.

## Obligations, composition, evidence

1. **Initialization:** complete root states enter the exact-depth search.
2. **Expansion closure:** all certified connected/resource-feasible states
   reach target depth.
3. **Prune preservation:** a terminal state failing an exact requirement has
   empty acceptance language.
4. **Acceptance:** the same fields construct and verify the final record.

Terminal iteration order affects only emission order. The bounded conformance
receipt compared exact beta/delta and required-mask strata and found no final
edge-mask differences.

