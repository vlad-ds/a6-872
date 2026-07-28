# PRUNE CERTIFICATE — RD-L3L-07-CLEAN-CHAIN-RECORD-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owners/scope:** all four low-s l3 clean-chain catalogues

## Exact frozen program points

| owner | member | dedup lines |
|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp` | `ChainRec` schema `17-20`; `build_spec` sort/unique `67` |
| s2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp` | `Rec` schema `9`; `getTemplates` sort/unique `70-74` |
| s3 | `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp` | `Rec` schema `9`; `getTemplates` sort/unique `70-74` |
| s4 | `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp` | `Rec` schema `9`; `getTemplates` sort/unique `70-74` |

## Exact state, predicate, and tie order

Before dedup the incoming carrier is
`(Spec B,L,start,exit,class_mask[120],loop_mask[144],internal macro path)`.
At one fixed `Spec`, sort lexicographically by
`(start,exit,cm.a,cm.b,lm.a,lm.b,lm.c)` and drop only adjacent equality in
all seven fields. In s1, `start=ROOT_START` is invariant at this site, so its
stored/sorted tuple is exactly `(exit,cm.a,cm.b,lm.a,lm.b,lm.c)`. The
lexicographically first equal record is retained; since all future-read
fields are equal, discovery/sort stability is irrelevant.

Every later read is listed by the record schema: orientation reads
`start,exit` and transforms both masks; caches and joins read all four
logical fields. Neither code path reads the internal macro sequence.

## Four obligations and composition

Every exact chain is constructed before this site. Equal full records have
identical orientations for every boundary target/source, identical cache
keys after orientation, identical support conflicts, and identical terminal
continuations. The final-kept equal record is therefore a same-site mutual
SUB dominator, proving PM. Expansion closure and acceptance are functions of
the retained fields. This composes with the earlier resource/disjointness
invariants and the later oriented-record dedup, which applies the same full
observable equality after relabeling.
