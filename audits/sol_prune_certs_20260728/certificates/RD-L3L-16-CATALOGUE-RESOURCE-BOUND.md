# PRUNE CERTIFICATE — RD-L3L-16-CATALOGUE-RESOURCE-BOUND

**Verdict:** CERTIFIED  
**Category:** BND  
**Owners/scope:** s2–s4 low-s kernel generators

## Exact frozen program points

- s2 metric/cyclic byte-identical generator members
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/general_kernel_generator.py`
  and
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/cyclic/general_kernel_generator.py`,
  `_resource_feasible:178-190`, calls `215-219,271-283`.
- s3 members
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records.cpp:25-27`
  and
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records_stream4_exactparent.cpp:25,28-39`.
- s4 members
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records.cpp:25-27`,
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5.cpp:25,28-44`,
  and
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5_exactparent.cpp:25,28-39`.

## Complete incoming carrier and exact predicate

The full carrier is the state from `RD-L3L-15` plus target loop count,
target beta, target/final deficiency, parent deficiency where the streamed
generator uses it, current depth, number of remaining loop slots, immutable
allowed/forbidden/required loop and incidence masks, and per-loop deficiency
bounds.

For current deficiency `d` and `r` remaining loops, keep exactly when
`d <= target_delta <= d+4r`. The C++ predicate drops on
`nd>D || nd+4*remAfter<D`; exact-parent variants substitute `parentD`.
The s2 generic code also keeps exactly when
`beta <= target_beta <= beta+4r` and neither target loop count nor current
resources are exceeded. Comparisons are inclusive. No tie exists; loop and
option order does not affect the predicate.

Downstream reads current masks/resources to attach loops, check exact final
beta/deficiency and required masks, build path covers, and serialize the
record.

## Universal bound, four obligations, and composition

Every nonempty subset of a loop's five incidences adds deficiency in `[0,4]`.
An attachment meeting `q>=1` old classes adds beta `q-1` in `[0,4]`.
Selected incidences are never removed, so neither resource is refunded.
Thus every completion of a rejected carrier misses its exact target. Root
states initialize with their exact resources; every feasible attachment is
expanded; PM follows from the universal interval; terminal equality and
later verification preserve acceptance. The independent DP universe checked
462 `(current,remaining,target)` cases with zero differences and exact
boundary strictness.
