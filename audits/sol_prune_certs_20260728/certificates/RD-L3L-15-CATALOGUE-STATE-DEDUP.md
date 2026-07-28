# PRUNE CERTIFICATE — RD-L3L-15-CATALOGUE-STATE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owners/scope:** s2–s4 low-s kernel generators

## Exact frozen program points

- s2 metric and cyclic copies:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/general_kernel_generator.py`
  and
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/cyclic/general_kernel_generator.py`;
  `_State:105-112`, `levels/next_levels:193-283`. The two members are
  byte-identical at SHA-256
  `95af13d90374c627e5b78ae1beca44ee010847baeb21f03656bc85d6fc39164b`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records.cpp`,
  `State` and `enumerate_kernels:10-12,27`; and
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records_stream4_exactparent.cpp:10-12,28-39`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records.cpp:10-12,27`,
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5.cpp:10-12,28-44`,
  and
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5_exactparent.cpp:10-12,28-39`.

## Full incoming state, predicate, and tie/order

For s2 the complete carrier is
`(GeneratorSpec,depth,root,loop_mask,class_mask,edge_mask,beta,delta)`.
Insertion into `set[_State]` drops only exact equality of all six frozen
fields under the same immutable spec/depth. Python set/hash iteration changes
only discovery order.

For C++ the complete carrier is
`(target L/finalD,parentD when present,depth,fixed root A,
EMask em,M128 cm,M192 lm,delta)`. `unordered_map<EMask,State>::emplace`
keeps the first state with an equal complete 720-incidence edge mask. At
fixed depth, `em` uniquely determines the selected loop set, class union,
and per-loop deficiency sum, so `cm,lm,delta` are equal as well. Loops are
visited by increasing ID and options by increasing five-bit mask; that order
only chooses an equal stored instance.

All later reads are unused-loop eligibility, class intersection, resource
bound, canonical removable-loop test, path-cover adjacency, exact masks, and
the final record.

## Four obligations and composition

Every allowed root subset enters the initial frontier. Equal full states have
identical legal options and identical successors under the immutable target
spec, proving expansion closure. The final-kept equal state is a same-site
mutual SUB dominator, proving PM. Terminal beta/deficiency/connectivity,
path-cover generation, and emitted records are functions of retained fields,
proving acceptance. This composes before canonical-parent filtering and
after option/resource predicates; all earlier replacements preserve the
complete edge set.
