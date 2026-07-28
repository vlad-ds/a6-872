# PRUNE CERTIFICATE — P1-L1S2-DP-SUCCESSOR-GATES

**Verdict:** CERTIFIED  
**Category:** INV/BND  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, owner beta-one DP

## Site and predicates

`solb/l1_euler_dp_certificate_j3_cpp.cpp`, `successors`, lines 259–290:

- a residual edge is consumable only when its source equals `current`
  (262–271);
- a new component choice is consumable only when its component bit remains
  set and `choice.extra <= remaining` (273–286);
- residual capacity greater than three fails closed (277–278).

Residual alternatives are visited by ascending residual index; choices are in
full-field sorted order. Both are unioned before exact state dedup.

## Carrier and downstream reads

Incoming state is the full normalized DP state. Choice carrier is
`(source row,component,extra,target,residual multiset)`. Downstream reads the
updated full state and terminal resource zeros.

## Four obligations

1. Initialization: all residual edges and all choices at `current` are
   considered.
2. Expansion: consuming either kind uses exactly one chronological exposed
   edge and preserves every other obligation.
3. Prune: a residual with another source cannot be the next seam; a component
   already chosen cannot be chosen again; a choice requiring more extra than
   remains cannot occur in any exact completion. Equality survives each
   comparison.
4. Acceptance: every legal next seam appears in one of the two loops and
   reaches its exact normalized successor.

Capacity three is not a lossy bound: an option has at most four exposed edges
for `j=3`, so after choosing the current one it contributes at most three.
