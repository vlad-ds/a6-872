# PRUNE CERTIFICATE — P3-L3-S10-COMPLETE-VERTEX-COVER-GATE

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers.rec`, lines 132–136,
especially `if len(seen)==n`, source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.
The two path records are inserted only when every selected-edge vertex was
visited.

## Full incoming carrier and downstream reads

The carrier is
`(selected_edges,edges,n,idx,gens,exits,adj,order,out,indeg,k=n,chosen,
starts,seen,paths)`. `paths` already contains each walk's complete vertex
order and translated `(generator_start,physical_exit,ordered_edge_path)`.
S10 `candidate_search:56–61` reads both starts and exits and preserves the
complete returned records in a found witness.

## Predicate, order, and ties

The exact keep predicate is cardinality equality `len(seen)==n`. Prior
repeated-vertex rejection makes `seen` a set of distinct selected-edge
indices, so the equality is equivalent to exact coverage. Start/path order
does not affect cardinality. There is no score or tie.

## Four obligations and composition

1. **Initialization:** the selected-edge tuple defines exactly the `n`
   vertices that a cover must contain.
2. **Expansion closure:** both certified start walks follow every chosen
   successor and add every encountered vertex.
3. **Prune preservation:** if fewer than `n` distinct vertices are visited,
   at least one selected incidence is absent from both paths, so the record
   is not a cover of the incoming edge set.
4. **Acceptance:** equality retains two disjoint paths whose union is exactly
   all selected edges, with every downstream-readable field intact.

This is the last structural gate before path-label normalization and exact
record dedup; those later substitutions cannot repair an incomplete cover.
