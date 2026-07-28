# PRUNE CERTIFICATE — RD-L3L-17-CATALOGUE-CONNECTED-ATTACHMENT

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Owners/scope:** all four low-s metric-kernel catalogues

## Exact frozen program points

- s1:
  `l3_s1_complete_release.zip::l3_s1_complete_release/s1_family_search.py`,
  `is_tree:78-88`, use in `two_loop_kernels:110-124`.
- s2:
  both exact generator members
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/general_kernel_generator.py`
  and
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/cyclic/general_kernel_generator.py`,
  attachment `251-280`, terminal graph verification `286-320`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records.cpp:27`;
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records_stream4_exactparent.cpp:28-39,48`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records.cpp:27`;
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5.cpp:28-44,61`;
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5_exactparent.cpp:28-39,48`.

## Complete state and exact predicate/order

The incoming carrier is
`(target beta,depth,root,selected edge/loop/class masks,delta,beta,
candidate unused loop and its nonempty incidence subset)`, plus the immutable
incidence tables. s1 applies the final predicate
`connected(E) && |E|=|V(E)|-1`.

For beta-zero C++ construction, keep a candidate iff
`popcount(current.class_mask & option.class_mask)==1`; zero is disconnected
and two or more creates positive rank. The generic s2 generator keeps iff
the intersection count `q>=1`, then updates beta by exactly `q-1` and later
requires exact target beta. Loops/options are visited exhaustively; order is
not a tie-break. Downstream reads all state masks, beta/delta, and the
selected edge graph for canonical parent, path covers, verification, and
output.

## Four obligations and composition

A root loop initializes a connected component. Any connected rooted final
kernel has a loop ordering in which each new loop touches the prior connected
prefix, so a corresponding expansion exists. Exact one-class attachment
preserves a tree; the generic `q-1` update preserves true cycle rank.
Zero-intersection candidates cannot become a valid history because this
selected loop would enter disconnected, proving PM; excessive rank is
handled by the exact beta resource/terminal predicate. Final graph
verification and path-cover generation consume the retained full edge set,
preserving acceptance. Full-state dedup and canonical-parent replacement
preserve these invariants.
