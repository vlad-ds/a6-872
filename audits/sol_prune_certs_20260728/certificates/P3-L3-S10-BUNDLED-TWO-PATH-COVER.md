# PRUNE CERTIFICATE INDEX — P3-L3-S10-BUNDLED-TWO-PATH-COVER

**Index verdict:** CERTIFIED; each production prune has its own corrected-schema
certificate below.  
**Category:** INDEX  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Frozen identity and common carrier

- Source:
  `pro/r0r1/superperm_certificate_pipeline/three_chain_delta3_certificates.py`,
  `component_data` lines 70–86 and `two_path_covers` lines 89–149.
- Source SHA-256:
  `2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.
- Owning consumer:
  `pro/r0r1/superperm_certificate_pipeline/s10_exact_kernel_search.py::
  candidate_search`, lines 55–61.

The full DFS carrier is
`(selected_edges,edges,n,idx,gens,exits,adj,order,out,indeg,k,chosen)`.
At terminal traversal it additionally contains `(starts,seen,paths)`.
An output path is the complete
`(generator_start,physical_exit,ordered_edge_path)` record. The s10 consumer
reads each start, each exit, and retains the complete path records in a found
witness; selected-edge identities are therefore part of the observable
language.

## One certificate per actual prune

| Program point | Category | Certificate | Verdict |
|---|---|---|---|
| duplicate legal adjacency target, lines 82–85 | SUB | `certificates/P3-L3-S10-ADJACENCY-TARGET-DEDUP.md` | CERTIFIED |
| link-count reachability interval, lines 115–118 | BND | `certificates/P3-L3-S10-LINK-COUNT-REACHABILITY-BOUND.md` | CERTIFIED |
| exact terminal link count, lines 119–121 | DIRECT / BND | `certificates/P3-L3-S10-EXACT-LINK-COUNT-GATE.md` | CERTIFIED |
| directed-cycle rejection, lines 101–113 and 119–121 | INV | `certificates/P3-L3-S10-CYCLE-REJECTION.md` | CERTIFIED |
| exactly two starts, lines 122–124 | INV / DIRECT | `certificates/P3-L3-S10-TWO-START-GATE.md` | CERTIFIED |
| repeated vertex across path walks, lines 125–131 | INV | `certificates/P3-L3-S10-REPEATED-VERTEX-GATE.md` | CERTIFIED |
| complete vertex coverage, lines 132–136 | INV / DIRECT | `certificates/P3-L3-S10-COMPLETE-VERTEX-COVER-GATE.md` | CERTIFIED |
| indegree-at-most-one expansion gate, lines 140–145 | INV | `certificates/P3-L3-S10-INDEGREE-ONE-GATE.md` | CERTIFIED |
| exchange of the two path labels, line 135 | O7 | `certificates/P3-L3-S10-PATH-LABEL-QUOTIENT.md` | CERTIFIED, O7 |
| exact canonical cover-record dedup, lines 99 and 135 | SUB | `certificates/P3-L3-S10-COVER-RECORD-DEDUP.md` | CERTIFIED |

The source order is exact: edges are lexicographically sorted; source
vertices are visited by stable nondecreasing adjacency length, ties by their
sorted-edge index; the no-link child precedes adjacency children; adjacency
targets retain the first of the ordered `tau2` then `shift` construction; and
final records are lexicographically sorted. These choices affect traversal
or output order, not the retained set.
