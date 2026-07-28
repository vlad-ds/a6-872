# PRUNE CERTIFICATE — RD-L3L-14-CATALOGUE-ROOT-QUOTIENT

**Verdict:** CERTIFIED  
**Category:** O7  
**Owners/scope:** all four low-s catalogues; canonical objects only

## Exact frozen program points

- s1:
  `l3_s1_complete_release.zip::l3_s1_complete_release/s1_family_search.py`,
  `normalized_record`, catalogue order loops `90-124`; production exporter
  `l3_s1_complete_release.zip::l3_s1_complete_release/export_all_k2.py:2-13`.
- s2 beta zero:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/kernel_catalog_s2.py`,
  `norm_record/catalogue:78-101`; exporters
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/export_t2.py:6-15`
  and
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/export_metric_kernels.py:4-16`.
- s2 beta one:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/cyclic/cyclic_kernel_catalog.py`,
  `catalogue` normalization/writer `59-79`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records.cpp`,
  root/path/output `27-33`; and
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records_stream4_exactparent.cpp:28-48`,
  invoked by
  `l3_s3_final_release.zip::l3_s3_final_release/regenerate_l4_d4.py:24-45`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records.cpp:27-33`,
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5.cpp:28-62`,
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5_exactparent.cpp:28-48`,
  selected by
  `l3_s4_complete_release.zip::l3_s4_complete_release/regenerate_catalogues.py:19-44`.

## Complete incoming state, quotient predicate, and order

Before quotient the carrier is
`(selected incidence edge set,root loop,ordered path cover,
all path starts/exits,class_mask,loop_mask,global symbol labeling)`.
Choose the chronological first path occurrence and retain only the orbit
representative whose start is `A=123456`; transform every port and every bit
of both support masks by the same symbol permutation. s1 explicitly tries
every path order then computes the unique normalizer. s2 constructs at the
fixed root incidence and tries every remaining path permutation. The C++
two-path generators require the selected `A` incidence to start one path and
write its fixed first port as serialized ID zero.

Path/order loops are exhaustive. If multiple construction histories produce
the same normalized record, `RD-L3L-21` applies full-record equality; no
orbit is chosen by a score.

All future reads are the normalized ports, complete masks, deficiency/branch
metadata supplied outside the record, and consumer support/boundary
predicates. No future read inspects the discarded raw symbol names.

## O7, four obligations, and composition

The global `S_6` action is bijective on permutation states, incidences,
rotation classes, marked loops, ports, and masks, and commutes with metric
weight, proper/improper transitions, path-cover feasibility, resource
counts, disjointness, and acceptance. Every raw carrier therefore initializes
an `A`-started representative; each raw expansion relabels to an implemented
expansion; quotient replacement retains an equal-orbit carrier; and an
accepted normalized carrier relabels back to an accepted raw carrier.
Composition is after complete path-cover construction and before serialized
record dedup/consumer joins. This is O7, not an O6 empty-language claim, and
it does not broaden the owners beyond canonical scope.
