# PRUNE CERTIFICATE — P1-L2J1-KERNEL-PATH-COVERS

**Verdict:** CERTIFIED  
**Category:** INV/BND/SUB  
**Owner/scope:** `cellclass:d4-l2j1-column`, s=1 beta-zero component kernels

`s1_family_search.py`, `k_path_covers`, lines 34–76, considers every proper
successor or endpoint for every selected incidence. It rejects impossible
remaining-edge counts, target indegree above one, directed cycles, wrong
start count, revisits, or incomplete coverage; emitted path tuples are sorted
and exact-set deduplicated. Incoming carrier is
`(selected incidence E,kpaths,complete proper adjacency,partial successor
map,indegrees,chosen count)`. Downstream reads exact path starts/exits and
class/loop masks. For surplus one the branch theorem makes proper-only
transitions exact. Every k-path cover has `|E|-k` moves, indegree at most one,
is acyclic, has k starts and covers E; conversely the checks construct it.
Dedup is full path-tuple equality and preserves downstream language.
