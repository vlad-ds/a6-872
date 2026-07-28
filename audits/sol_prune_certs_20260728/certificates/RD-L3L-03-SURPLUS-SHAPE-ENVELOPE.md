# PRUNE CERTIFICATE — RD-L3L-03-SURPLUS-SHAPE-ENVELOPE

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT — declared proof reduction  
**Owners/scope:** low-s l3 s1–s4, canonical scope

## Exact frozen identity

| owner | frozen proof member and lines | exact branch consumer |
|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/L3_S1_COMPLETE_OBSTRUCTION.md:13-78` | `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp:83-84,91-103` (`T2`) |
| s2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/L3_S2_COMPLETE_OBSTRUCTION.md:64-171` | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp:90-101` (`U2`,`T2`) |
| s3 | `l3_s3_final_release.zip::l3_s3_final_release/L3_S3_COMPLETE_OBSTRUCTION.md:13-60` | `l3_s3_final_release.zip::l3_s3_final_release/run_all.py:39-43`; `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp:90-101` (`T2`,`U2`,`L4`) |
| s4 | `l3_s4_complete_release.zip::l3_s4_complete_release/L3_S4_COMPLETE_OBSTRUCTION.md:19-85` | `l3_s4_complete_release.zip::l3_s4_complete_release/run_all.py:28-40`; `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp:90-101` (`T2`,`U2`,`V2`,`W2`) |

## Exact keep/drop predicate and order

For beta zero, the exact invariant
`sum_H(|L_H|-1)=s` partitions the local surplus. After `RD-L3L-01` fixes a
multi-loop split component `A`, the surviving anomaly loop counts are:

- s1: `|L_A|=2` only;
- s2: `|L_A|=3`, or `|L_A|=2` with the remaining unit carried by one
  one-block two-loop tree;
- s3: `|L_A| in {2,3,4}`;
- s4: `|L_A| in {2,3,4,5}`.

All other loop counts/partitions are dropped by the equality, not by a search
heuristic. The drivers enumerate prefixes in the explicit orders shown
above; prefix order has no semantic tie-break. For s2 T2, s3 T2/U2, and s4
T2/U2/V2, the consumer intentionally projects away which clean component
carries the remaining surplus; that projection is separately certified in
`RD-L3L-23`.

## Complete incoming state and future reads

The incoming carrier contains the full component incidence forest:
for every component its selected incidence/class/loop sets, local beta,
local deficiency, local surplus, and block occurrences; it also carries the
ordered identity of `A` and all clean components. Earlier exact-edge
deduplications preserve these values.

The consumer's complete future-read projection is
`(prefix,|L_A|,d_A,u1,a2,u2,class_mask_A,loop_mask_A,N,Delta-d_A,
exactComplement)`. It never branches on a hidden clean-surplus partition.
For the exact top shapes there is no hidden surplus; for relaxed shapes,
`RD-L3L-23` proves language inclusion.

## Four obligations and composition

Every initial beta-zero route has a component partition. Adding the exact
nonnegative integers `|L_H|-1` gives one and only one listed shape, so
expansion closure reaches its prefix. A branch outside the list violates the
fixed total surplus, while equal projected hidden partitions retain a
same-site relaxed carrier. Thus PM holds. Each listed prefix and every
retained deficiency is included in the frozen drivers, and terminal
acceptance reads only the declared projection. This reduction composes with
the beta dispatch before it, the capacity cap after it, and the explicit
relaxation certificate where clean structure is erased.
