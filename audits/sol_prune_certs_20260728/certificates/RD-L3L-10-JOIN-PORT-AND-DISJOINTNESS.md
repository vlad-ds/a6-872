# PRUNE CERTIFICATE — RD-L3L-10-JOIN-PORT-AND-DISJOINTNESS

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Owners/scope:** all four low-s l3 joins

## Exact frozen program points

- s1:
  `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp`,
  `solve_kernel:91-100`.
- s2:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp`,
  `searchGeneric:90-100`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp`,
  `searchGeneric:90-100`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp`,
  `searchGeneric:90-100`.

## Complete incoming carrier and predicate

At the join site the complete carrier is
`(branch prefix,d,anomaly ports u1/a2/u2,anomaly class/loop masks,
ordered layout, three complete oriented record vectors, chosen records
r0/r1/r2, accumulated class/loop masks, exactComplement,stopFirst)`.
Future code reads every listed port/mask, the branch mode, and list sizes;
it reads no internal clean-chain history.

Boundary equations are already exact in the three query functions. The join
then keeps each list record iff both its class and loop masks are disjoint
from the anomaly. It drops a layout if any list is empty. Pair formation
keeps iff accumulated class masks and loop masks are pairwise disjoint; the
third record is tested likewise (or by exact complement plus loop
disjointness in `RD-L3L-11`).

## Tie/order and four obligations

s2–s4 choose `iz` so the other two list-size product is minimum, scanning
`z=0,1,2`; strict `<` retains the first index on a tie. s1 chooses the
smaller of outer lists with `<=`. These choices only permute the three
symmetric conjunctions; all candidates on the chosen pair are scanned.

Exact oriented lists initialize every boundary-compatible chain. Mask union
preserves the disjoint-support invariant after each expansion. A conflicting
selected class or boundary loop cannot be removed by later union, so every
rejected carrier has no valid completion and PM holds. A terminal triple
passes exactly the boundary and support conditions read by acceptance. This
site composes after full-record cache substitution and before exact/relaxed
terminal mode; neither mode weakens the mandatory conflicts.
