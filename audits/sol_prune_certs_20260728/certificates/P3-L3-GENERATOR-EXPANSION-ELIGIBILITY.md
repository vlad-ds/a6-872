# PRUNE CERTIFICATE — P3-L3-GENERATOR-EXPANSION-ELIGIBILITY

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** l3 s5–s8 general generator

## Identity and predicate

- Source/function: `general_kernel_generator.py::enumerate_kernels`
- Lines: 251–267
- Branch carrier: full current `_State`, proposed loop ID, proposed complete
  incidence subset, and immutable `GeneratorSpec`
- Predicate: skip already selected/disallowed loops; reject subsets touching
  forbidden classes or omitting required incidences

All loop/subset fields are read by the subsequent connectedness/resource
transition. No tie or representative preference exists.

## Obligations, composition, evidence

1. **Initialization:** loop scan covers all 144 IDs.
2. **Expansion closure:** every unused allowed loop and every admissible
   subset proceeds to the attachment test.
3. **Prune preservation:** a rejected branch violates an exact non-reusable
   loop, allowed-universe, forbidden-class, or mandatory-incidence condition.
4. **Acceptance:** final records are rechecked for loop/edge requirements and
   forbidden-mask disjointness.

Loop order changes discovery only. The bounded independent receipt exercised
these API coordinates and observed zero differences.

