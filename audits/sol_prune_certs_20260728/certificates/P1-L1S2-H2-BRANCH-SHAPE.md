# PRUNE CERTIFICATE — P1-L1S2-H2-BRANCH-SHAPE

**Verdict:** CERTIFIED  
**Category:** INV  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, beta-zero `h=2` packet branch

## Site and predicate

Immutable release `s2_beta0_h2_packet_release.zip`, SHA-256
`bbca59b10d0c977fc5429311c7953771515be663a36a808f04edaa9c519d8d1d3`.
Archive member
`h2_packet_release/source/packet_filter_s2_beta0_h2.cpp`, lines 140–205:

- enumerates all `C(5,2)2^3=80` overlays for each input cover;
- constructs the exact selected-incidence components;
- retains only total beta zero, exactly two bad and 21 good components;
- requires both bad components to be beta-zero with positive deficiency and
  sorted deficiency multiset `{1,2}`.

Loop, class, and overlay iteration are ascending; component-map key order
only labels components.

## Carrier and downstream reads

Incoming:
`(cover[25],keep mask,bits,selected incidences,component loops/edges,beta,
deficiency)`. Downstream packet relaxation reads the 21 good-component loop
sets and assigns each entered loop its exact good owner.

## Four obligations

1. Initialization: all 80 selected-incidence overlays per cover are visited.
2. Expansion: DSU components and deficiency totals retain every selected
   incidence.
3. Prune: the block/phase reduction for this branch requires precisely
   `beta=0,h=2,g=21` and bad deficiencies `{1,2}`; a rejected overlay belongs
   to another analytic/finite branch, not this relaxation.
4. Acceptance: every overlay in this branch reaches packet-column
   construction with all owner data intact.

This branch certificate does not cover the unavailable `h=3,J_good=1` sweep.
