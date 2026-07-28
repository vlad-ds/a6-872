# PRUNE CERTIFICATE — P3-L3-S10-PATH-LABEL-QUOTIENT

**Verdict:** CERTIFIED, O7  
**Category:** O7  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers.rec`, line 135,
`tuple(sorted(paths,key=lambda x:x[0]))`, source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.

## Full incoming carrier and downstream reads

The carrier is the complete accepted pair
`(path0,path1)`, each path being
`(generator_start,physical_exit,ordered_edge_path)`, together with the full
incoming selected-edge set and DFS arrays that produced it. S10
`candidate_search:56–61` reads each start as a dictionary key, requires the
two distinguished starts, reads the corresponding exits for exact port
weights, and retains both complete path records in any found witness.

## Quotient, order, and tie rule

The two paths are unlabeled. The action exchanges path0 and path1 while
preserving every field within each record. Production chooses ascending
`generator_start`. The preceding exactly-two-start and disjoint-cover gates
make the starts distinct, so the key order has no tie. This is a final-kept
same-site representative of the two-element label orbit.

## Four obligations and composition

1. **Initialization:** terminal construction creates one full record from
   each of the two distinct starts.
2. **Expansion closure:** exchanging the two path labels changes no DFS link,
   selected edge, start/exit pairing, or edge order within a path.
3. **Prune preservation:** both labelings map to the same final-kept sorted
   pair with every downstream-readable field preserved.
4. **Acceptance:** the consumer indexes paths by their intrinsic starts, so
   its fixed-start and port-weight predicates are invariant under pair
   exchange.

This quotient follows all structural gates and precedes exact record dedup.
It is O7 symmetry only and supplies no O6 credit.
