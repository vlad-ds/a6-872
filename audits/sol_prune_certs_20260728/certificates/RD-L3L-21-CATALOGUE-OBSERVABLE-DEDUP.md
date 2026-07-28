# PRUNE CERTIFICATE — RD-L3L-21-CATALOGUE-OBSERVABLE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owners/scope:** all four low-s serialized metric catalogues

## Exact frozen program points

- s1:
  `l3_s1_complete_release.zip::l3_s1_complete_release/s1_family_search.py`,
  `normalized_record` and catalogue `out` sets `90-124`; writer
  `l3_s1_complete_release.zip::l3_s1_complete_release/export_all_k2.py:4-13`.
- s2 beta zero:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/kernel_catalog_s2.py`,
  `norm_record/catalogue:78-101`; writers
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/export_t2.py:9-15`
  and
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/export_metric_kernels.py:6-16`.
- s2 beta one:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/cyclic/cyclic_kernel_catalog.py`,
  `catalogue` set/writer `59-79`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records.cpp`,
  `Rec:12`, final sort/unique/write `33`;
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records_stream4_exactparent.cpp:12,48`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records.cpp:12,33`;
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5.cpp:12,61-62`;
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5_exactparent.cpp:12,48`.

## Complete state, predicate, and tie/order

Before dedup the carrier is
`(normalized ordered path cover,all normalized path starts/exits,
complete class_mask,complete loop_mask,construction parent/history)`.
The full consumer-visible two-path record is
`(p0,u1,a2,u2,cm.a,cm.b,lm.a,lm.b,lm.c)`. `p0` is the fixed normalized
`A`/serialized ID zero; C++ therefore stores the remaining three ports and
all five mask words. Python sets drop only equality of the complete ports
tuple and both integer masks. C++ lexicographically sorts and drops only
equality of `(u1,a2,u2,cm.a,cm.b,lm.a,lm.b,lm.c)`, keeping the first equal
history. Writer order is sorted/deterministic where specified; order is not
read by the consumer.

The probe later reads exactly `u1,a2,u2`, all class/loop words, and the fixed
`p0=A`; it never reads path interiors, selected-edge parent, or generator
history.

## Four obligations and composition

Every accepted path cover constructs the full observable record before this
site. Equal records have identical oriented boundary queries, support
conflicts, complement/relaxed join behavior, and terminal acceptance. The
final-kept equal record is therefore a same-site mutual SUB dominator,
proving PM and expansion closure. The writer emits every distinct carrier
and the loader reconstructs all future-read fields, preserving acceptance.
The independent receipt scanned 40 packaged catalogues for exact width,
normalization, support cardinalities, and duplicate absence.
