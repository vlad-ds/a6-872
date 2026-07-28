# PRUNE CERTIFICATE — G2-P05B-BETA-JMINUS1-CAPACITY

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** S7/S8 `beta=j-1=1` branches.

## Site and predicate

`two_three_hole_maxsplit_obstruction.py:195-210,231-249`. Compute the maximum over every deficiency composition and reject only when `cap < target`; equality is retained for the separately enumerated four-port branch.

## Carrier schema and downstream reads

Incoming `(r,p,D,M,S,deficiency composition,target)` where `p` slots use endpoint-safe table `S`, others use `M`. Downstream reads the maximum capacity and equality profiles.

## Corrected-schema proof

Initialization uses independently enumerated `M,S`. Expansion in `max_slot_capacity` visits every `d=0..left` at every slot. Prune preservation is universal because `cap` is the maximum over all completions. Strict comparison matches the theorem; equality is not discarded. Acceptance needs at least `target` clean components. Production order applies this before any finite branch search, so no later replacement can invalidate it.

## Evidence

The checker establishes `M=[4,4,7,7]`, all safe tables `[3,4,7,7]`, and exhaustively records maximizing profiles. Frozen output path: each release's `two_three_hole_maxsplit_obstruction_output.json`.

