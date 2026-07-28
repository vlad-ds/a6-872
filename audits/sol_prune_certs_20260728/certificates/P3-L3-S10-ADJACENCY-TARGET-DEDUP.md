# PRUNE CERTIFICATE — P3-L3-S10-ADJACENCY-TARGET-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::component_data`, lines 70–86, especially
82–85, source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.
For one source edge, `tuple(dict.fromkeys(targets))` discards a later target
iff its exact target-edge tuple equals an earlier target.

## Full incoming carrier and downstream reads

The carrier is
`(selected_edges,by_c,gens,edge_by_gen,exits,adj,c,cyc,pos,ps,i,p,y,u,e,
targets)`, with exact permutation, class, loop, generator, exit, and edge
identities. Targets are tried in the fixed construction order
`base.tau2(u)` then `base.shift(y)`, when present. `two_path_covers:94–96,
140–145` reads only each retained target edge ID as a legal outgoing choice.
The s10 consumer at `s10_exact_kernel_search.py:56–61` reads starts, exits,
and complete ordered edge paths from the resulting covers.

## Predicate, order, ties, and dominator

Equality is full tuple equality of the target selected edge, not a digest.
`dict.fromkeys` retains the first equal target at this same site; because both
values are identical, first-source order is unobservable. There is no score
or partial-key tie.

## Four obligations and composition

1. **Initialization:** both algebraically legal target constructions are
   evaluated for every selected source edge.
2. **Expansion closure:** every distinct target edge survives in adjacency.
3. **Prune preservation:** duplicate occurrences choose the identical
   `out[source]=target` successor and hence have equal DFS continuation
   languages; the final-kept first occurrence is a same-site dominator.
4. **Acceptance:** output paths record edge identities, not the multiplicity
   of identical adjacency derivations, so the retained successor preserves
   every downstream field.

This exact dedup precedes all DFS invariant and bound gates. It preserves the
adjacency relation on which those certificates are stated.
