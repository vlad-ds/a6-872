# PRUNE CERTIFICATE — P3-L3-S10-LINK-COUNT-REACHABILITY-BOUND

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers.rec`, lines 115–118,
source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.
With `rem=n-k`, the exact drop predicate is
`chosen > n-2 or chosen + rem < n-2`.

## Full incoming carrier and downstream reads

The complete carrier is
`(selected_edges,edges,n,idx,gens,exits,adj,order,out,indeg,k,chosen)`.
`out` records every chosen successor, including `-1`; `indeg` records every
current incoming-link count. At acceptance, terminal code derives
`starts,seen,paths`; s10 `candidate_search:56–61` reads both starts, both
exits, and retains the complete ordered edge paths in a found witness.

## Bound, order, and ties

Exactly `rem` source vertices remain undecided and each can contribute at
most one link. Thus every completion has final link count in the closed
interval `[chosen,chosen+rem]`. A two-path forest on `n` vertices needs
exactly `n-2` links. The code drops only when this target lies strictly
outside the interval; equality on both boundaries is retained. Sources use
stable nondecreasing adjacency length, ties by sorted-edge index; the
no-link child is tried before adjacency children. There is no score tie.

## Four obligations and composition

1. **Initialization:** recursion starts at `(k,chosen)=(0,0)` with all source
   decisions available.
2. **Expansion closure:** a retained state tries the no-link choice and every
   legal adjacency link for source `order[k]`.
3. **Prune preservation:** the interval proof is universal over all remaining
   choices; a rejected state has no completion with `n-2` links.
4. **Acceptance:** the terminal exact-count gate retains the target value and
   constructs complete path records.

Earlier adjacency dedup preserves the target relation. Later indegree and
cycle gates only shrink the completion set, so they cannot invalidate this
upper/lower reachability bound.
