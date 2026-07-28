# PRUNE CERTIFICATE — P3-L3-GENERATOR-RESOURCE-FEASIBILITY

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity and schema

- Source/function: `general_kernel_generator.py::_resource_feasible`
- Lines: 178–190; calls at 217 and 279–280
- Carrier: `_State(root,loop_mask,class_mask,edge_mask,beta,delta)` plus
  immutable `GeneratorSpec(target_loops,target_beta,target_delta,...)`

The predicate rejects negative remaining depth, current `beta` or `delta`
above target, or targets outside:

```text
delta .. delta + 4*remaining
beta  .. beta  + 4*remaining
```

Both endpoints are inclusive; there is no ordering tie.

## Downstream reads and proof

Every future selected loop has a nonempty subset of five incidences, hence
deficiency increment `0..4`. Connectivity requires overlap `r>=1`, and beta
increments by `r-1`, hence `0..4`. Both resources are monotone and have no
refund. Therefore every completion lies inside both intervals.

## Four obligations

1. **Initialization:** root subsets are checked with their exact beta zero and
   exact root deficiency.
2. **Expansion closure:** each transition applies the exact increments before
   the next bound test.
3. **Prune preservation:** a state outside either interval has empty
   completion language, so no replacement carrier is required.
4. **Acceptance:** terminal code requires equality to both targets.

## Composition and finite evidence

The bound precedes exact terminal requirements and cannot remove an accepting
state. Iteration order is irrelevant because the predicate is state-local.
The kernel-generator conformance receipt queried every safe beta/delta stratum
in three independently enumerated bounded universes with zero differences;
it supports implementation conformance but does not replace this no-refund
proof.

