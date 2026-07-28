# PRUNE CERTIFICATE — P3-L3-METRIC-LINK-COUNT-BOUND

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** all l3 exact-kernel consumers

## Identity

- Source/function: `solb/solb4_metric_path_covers.py::k_path_covers`
- Lines: 208–213 and 249–259
- Predicate: require at least `k` edges and prune when chosen links exceed, or
  cannot reach, `required_links=edge_count-k`

The DFS carrier is `(depth,chosen_links,outgoing[],indegree[])` over the
normalized exact edge tuple. Every remaining source contributes exactly zero
or one outgoing link. A cover by `k` nonempty paths has exactly
`edge_count-k` links.

Strictness is exact: `>` and `<` reject only impossible branches; equality is
retained. Search order is a stable outdegree ordering, but every no-link and
every legal link branch remains.

## Four obligations

1. **Initialization:** zero links at depth zero.
2. **Expansion closure:** each source branches over no link and every
   adjacency target.
3. **Prune preservation:** a branch outside the reachable exact-link interval
   cannot finish with the required count.
4. **Acceptance:** terminal code rechecks exact count and acyclicity.

This composes with indegree/cycle invariants. There is no independent finite
receipt for this DFS; the integer interval is exact for every remaining
branch.

