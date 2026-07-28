# PRUNE CERTIFICATE — RD-L3L-23-HIDDEN-DECORATION-RELAXATION

**Verdict:** CERTIFIED  
**Category:** DIRECT / SUB — declared proof projection plus executable relaxed join  
**Owners/scope:** s2 T2; s3 T2/U2; s4 T2/U2/V2

## Exact frozen identity

| scope | proof-level projection | executable mode and relaxed join |
|---|---|---|
| s2 T2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/L3_S2_COMPLETE_OBSTRUCTION.md:147-158` | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp:90-101`, relaxed `searchGeneric:95`, switch `main:101` (`exact = pre=="U2"`, so T2 is false) |
| s3 T2/U2 | `l3_s3_final_release.zip::l3_s3_final_release/L3_S3_COMPLETE_OBSTRUCTION.md:114-123` | `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp:90-101`, relaxed `searchGeneric:95`, switch `main:101` (`exact = pre=="L4"`) |
| s4 T2/U2/V2 | `l3_s4_complete_release.zip::l3_s4_complete_release/L3_S4_COMPLETE_OBSTRUCTION.md:74-85,196-200` | `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp:90-101`, relaxed `searchGeneric:95`, switch `main:101` (`exact = pre=="W2"`) |

## Complete raw and projected carriers

Before projection, the proof carrier is
`(cell/shape,d_A,split anomaly full incidence graph and two-block path cover,
ordered clean components,each clean component's complete incidence graph,
hidden surplus partition,internal full-loop/class decoration,three ordered
regions and their exact external interval-macro records)`.

The projected executable carrier is
`(prefix,d_A,N,Delta-d_A,anomaly u1/a2/u2 and complete masks,
ordered layout,three oriented clean record vectors with
start/exit/class_mask/loop_mask,accumulated masks,exactComplement=false,
stopFirst=true)`. These are all future-read fields at `searchGeneric:90-100`.
The consumer never reads the erased identity, internal incidence graph, or
hidden full-loop decoration of a clean one-block component.

## Exact keep/drop predicate and order

The proof projection maps every raw decorated clean component to its
H2-prime interval-macro external record and erases the hidden decoration.
Equal projected records use the full-record SUB certificate. At the
executable switch, every listed prefix sets `exactComplement=false`.
`searchGeneric:95` then enumerates every triple from the three lists and
keeps exactly pairwise class- and loop-disjoint triples; it imposes no exact
120-class complement or hidden-decoration compatibility constraint.

The list-pair order is the minimum-product choice from line 93, with first
index retained on a tie; all triples are still scanned. Early stop occurs
only on a positive relaxed residual.

## Four obligations and composition

Every raw route initializes a projected external record for each clean
one-block component. Extending a raw decorated route extends the same
projected interval-macro carrier, giving expansion closure. Erasure enlarges
the downstream language: the actual raw placement/support remains among the
resource-compatible external-record triples, while additional unrealizable
triples may be admitted. Thus the final-kept projected carrier is a
same-site language superset and PM holds. Any accepted raw route is accepted
by the relaxed join, so a zero of that superset implies raw zero. This
certificate composes with the shape projection in `RD-L3L-03`; exact top
branches s1, s2 U2, s3 L4, and s4 W2 are excluded and use `RD-L3L-11`.
