# PRUNE CERTIFICATE — P1-L1S3-RIGID-SKELETON-GATE

**Verdict:** CERTIFIED  
**Category:** INV/DIRECT  
**Owner/scope:** `cellclass:d4-l1s3j3-delta2`, beta-zero rigid overlays
strictly before packet-key identity

## Site and predicate

`source/scan_packet_keys_chunk.py`, lines 20–32. For every entered cover, the
code enumerates all `C(5,3)2^2=40` selected-incidence overlays, constructs the
exact incidence components through `test_beta1_ports_one.skeleton` lines
38–57, then retains iff total `beta==0`, number of bad components `h==2`, and
number of good components `g==20`.

Cover order, lexicographic three-subset order, and lexicographic two-bit order
are exhaustive; none is a tie winner.

## Full carrier and downstream reads

Carrier:
`(cover,keep[3],cut[2],bits[2],selected owners by class,loop degrees,
components=(loops,classes,edges,beta,deficiency))`. The next site reads the
full ordered good-component loop ownership to build a packet key.

## Four obligations

1. Initialization: all forty overlays per cover are visited.
2. Expansion: `skeleton` retains every selected incidence and computes
   connected components, beta, and deficiency exactly.
3. Prune: the phase-cactus equality reduction for this beta-zero family
   forces exactly two bad and twenty good components with total beta zero;
   rejected overlays lie outside the reduced branch.
4. Acceptance: every retained overlay reaches the full-key construction with
   its component carrier intact.

Certification stops at the subsequent SHA-only identity site; this file gives
no proof credit to that site or its descendants.
