# PRUNE CERTIFICATE — P3-L3-GENERATOR-CONNECTED-ATTACHMENT

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity and predicate

- Source/function: `general_kernel_generator.py::enumerate_kernels`
- Lines: 268–280
- Predicate: reject a proposed loop subset when
  `r=popcount(lcm & state.class_mask) < 1`

The full carrier is `_State(root,loop_mask,class_mask,edge_mask,beta,delta)`;
the branch additionally has `(loop_id,lcm,lem,loop_delta)`. Downstream uses
all those values. There is no tie rule.

## Proof and order

A selected loop with zero common selected classes is disconnected from the
current incidence component. Conversely, every connected final incidence
graph has a root-first loop ordering: contract the already reached bipartite
subgraph and choose the next loop on a path leaving it. That loop shares at
least one selected class with the reached class set. Thus rejecting this
particular disconnected attachment does not reject the final object; some
connected construction order survives.

## Four obligations

1. **Initialization:** the root is a connected one-loop component.
2. **Expansion closure:** every unused allowed loop and incidence subset with
   `r>=1` is expanded.
3. **Prune preservation:** every connected target has a retained root-first
   history; the rejected history cannot itself be a connected partial carrier.
4. **Acceptance:** `verify_kernel` checks connectedness of emitted records.

## Composition and evidence

The exact beta update `beta += r-1` follows at lines 271–277, so this invariant
composes with the resource bound. Loop iteration order affects discovery only.
The independent receipt’s broken `r>=2` negative control missed 3,456 kernels,
while the production `r>=1` rule had zero differences; that is targeted finite
evidence for the strictness used here.

