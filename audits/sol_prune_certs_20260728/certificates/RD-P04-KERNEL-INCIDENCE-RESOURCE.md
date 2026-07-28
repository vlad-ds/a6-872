# INDEX — RD-P04-KERNEL-INCIDENCE-RESOURCE

Verdict: INDEX; the linked single-predicate certificates carry the verdicts

Category: INV / BND

Owners: l2 s1/s2 packed branches and s1/s2 twocolour kernel catalogues

RD-P04 is not a bundled per-prune certificate.

## Production identities

The S1-family implementation has SHA-256
`6a89e4878b84856c5d06b4f8e58805055cac088727120a255ab4b592acc773cd`
at each exact source:

- archive member
  `s1_j2_x0_complete_release_v2/s1_family_search.py`;
- archive member
  `s2_j2_x0_complete_release/src/s1_family_search.py`;
- `pro/theorems/s1_j2_two_colour_release/s1_family_search.py`.

The S2 metric-cover implementation has SHA-256
`5baa93b0bf8c678ab2bba36f83548c046b87e01c3990c72b88326478de5b45df`
at archive member
`s2_j2_x0_complete_release/src/kernel_catalog_s2.py` and
`pro/theorems/s2_j2_x1_release/kernel_catalog_s2.py`.

In the l2 s1 archive, `run_all.py` lines 9-18 runs
`export_all_k2.py` after the local C++ builder, so the Python export
overwrites the S2/T2 files before either search. The local builder is not the
production identity for this index. The S2 metric wrapper delegates kernel
enumeration to the hash-bound general generator indexed by RD-P16.

## Single-predicate children

- `certificates/RD-P04A-LOOP-PAIR-ADMISSIBILITY.md`
- `certificates/RD-P04B-INCIDENCE-CARDINALITY.md`
- `certificates/RD-P04C-CONNECTED-INCIDENCE-TREE.md`
- `certificates/RD-P04D-PATH-LINK-COUNT.md`
- `certificates/RD-P04E-PATH-INDEGREE.md`
- `certificates/RD-P04F-PATH-ACYCLIC.md`
- `certificates/RD-P04G-PATH-START-COUNT.md`
- `certificates/RD-P04H-PATH-SPANNING.md`

Each child states its own exact site, predicate, full carrier and downstream
reads, four corrected-schema obligations, and composition. Symbol
normalization and final record dedup are outside this index and remain in
RD-P05 and RD-P14. The S2 general-generator sites remain in the nine
per-prune certificates linked by RD-P16.
