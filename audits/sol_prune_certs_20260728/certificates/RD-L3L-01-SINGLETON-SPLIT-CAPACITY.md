# PRUNE CERTIFICATE — RD-L3L-01-SINGLETON-SPLIT-CAPACITY

**Verdict:** CERTIFIED  
**Category:** BND / DIRECT — declared proof reduction  
**Owners/scope:** low-s l3 s1–s4, canonical scope

## Exact frozen identity

This is a proof-level branch reduction, not an implementation `continue`.
The frozen proof and the consumer entry point that receives its surviving
branches are:

| owner | frozen archive member and proof lines | owning consumer entry |
|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/L3_S1_COMPLETE_OBSTRUCTION.md:37-55` | `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp:83-84,102-103` (`loadT`, `layouts_for`, `main`) |
| s2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/L3_S2_COMPLETE_OBSTRUCTION.md:64-96` | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp:85-101` (`loadMetric`, `searchGeneric`, `main`) |
| s3 | `l3_s3_final_release.zip::l3_s3_final_release/L3_S3_COMPLETE_OBSTRUCTION.md:25-33` | `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp:85-101` |
| s4 | `l3_s4_complete_release.zip::l3_s4_complete_release/L3_S4_COMPLETE_OBSTRUCTION.md:19-54` | `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp:85-101` |

## Exact keep/drop predicate and order

At the proof frontier, let `A` be the unique component with block
multiplicity two. Drop the branch `|L_A|=1`; retain `|L_A|>=2`. There is no
tie-break or iteration-order dependence.

If `A` is a singleton, every one-block tree is an interval macro by the
declared H2-prime incoming invariant, and both pieces of `A` are intervals of
its marked-loop cycle. The complete route would therefore be one exact chain
of `B` interval macros with exposed budget `Delta+5(B-kappa)`. The four
strict contradictions are:

| s | blocks `B` | budget | exact capacity |
|---:|---:|---:|---:|
| 1 | 27 | 19 | `M(19)=25 < 27` |
| 2 | 26 | 18 | `M(18)=24 < 26` |
| 3 | 25 | 17 | `M(17)=24 < 25` |
| 4 | 24 | 16 | `M(16)=22 < 24` |

## Complete incoming state and future reads

The incoming proof carrier is
`(e,l,s,Delta,j,x,beta,v,kappa,B,{H})`, where each component record contains
its selected loop/class/incidence sets, local deficiency, local surplus,
ordered maximal blocks, and block multiplicity; it also identifies `A`.
The declared frontier invariants are incidence-tree components, exact
deficiency additivity, `B-kappa=1`, and H2-prime for one-block trees.

After this reduction the executable consumers read only the surviving
anomaly prefix/loop count, `d_A`, normalized ports
`(p0,u1,a2,u2)`, complete class/loop masks, clean component count, and clean
budget. They never read a dropped singleton history.

## Four obligations and composition

Initialization assigns every raw route its complete component/block carrier.
The exact block decomposition identifies the sole repeated component, so
expansion reaches either the singleton or multi-loop branch. The universal
capacity theorem proves that every completion of the singleton branch is
impossible, with the code-facing strict comparison shown above; therefore PM
holds without a replacement carrier. Every non-singleton carrier reaches the
listed consumer entry point, whose prefixes cover all retained loop counts.
Acceptance is preserved because a complete raw route in the dropped branch
would contradict the exact chain bound, while all other routes continue into
the finite search. This reduction composes before the shape and deficiency
reductions in `RD-L3L-02/03`.
