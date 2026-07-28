# PRUNE CERTIFICATE — RD-P05-KERNEL-SIGNATURE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB / O7  
**Owners:** all inspected exact kernel catalogues

## Identity and ordering

At `s1_j2_x0_complete_release_v2.zip!/build_component_kernels.cpp:2,6-8`,
`set<Rec>` equality is exact equality of the ordered port vector and all five
mask words. `kernel_catalog_s2.py:78-101` normalizes the first path start to
`123456`, enumerates every order of the remaining paths, and deduplicates the
full tuple `(ordered ports,class_mask,loop_mask)`.

The shared generator's same-depth `_State` and final `edge_mask` dedups are
separately covered by the byte-identical
`P3-L3-GENERATOR-FROZEN-STATE-DEDUP.md` and
`P3-L3-GENERATOR-FINAL-EDGE-DEDUP.md` certificates.

## Full state and downstream reads

Raw histories additionally contain selected-incidence and path construction
order. Consumers read only exact stratum, ordered ports, and all masks. For
the normalized catalogue they later apply the unique symbol relabeling that
sends the first start to the requested physical start.

## SUB and O7 proof

Full-signature duplicates have identical downstream languages. Their
final-kept same-site representative is the unique set element and is never
evicted. For normalization, the 720 symbol relabelings act equivariantly on
ports, W3, rotation classes, loops, and masks; every rejected orbit member is
recovered by relabeling the kept normalized record. This is O7, not O6.

Initialization constructs the full signature before comparison; expansion
from equal keys is equal; prune preservation uses the final set element; and
acceptance reads no discarded history. Existing independent evidence is
`audits/sol_gaps_task_b_20260728/task_b_equivariance_receipt.json`, whose
universe is all 720 relabelings rather than output from this catalogue.

