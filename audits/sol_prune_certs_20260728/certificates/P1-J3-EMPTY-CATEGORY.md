# PRUNE CERTIFICATE — P1-J3-EMPTY-CATEGORY

**Verdict:** CERTIFIED  
**Category:** DIRECT / SUB  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`,
`(3,1,1,4,3,0,0)`, metric/all-object

## Identity and predicate

Source:
`s1_j3_x0_complete_release/src/build_clean_catalog.cpp`, `main`, line 15.
After all chains for `(B,L,mode)` are processed, the code retains the
category iff `!c.recs.empty()`. Iteration is `B=0..4`, `L=1..10`, modes in
literal order `b,i,t,u`; no tie exists.

## Full state and downstream reads

The group state is
`Cat{B:int,L:int,mode:char,recs:vector<Rec>}`, with
`Rec{start:uint16,exit:uint16,Mask{c0,c1,l0,l1,l2}}`. Consumers read every
category field to select a stratum and every record endpoint/mask during
joins. There is no later read of the identity of a category containing zero
records; case generation also ranges only over nonempty category IDs.

## Proof and obligations

An empty category denotes the empty frontier. Dropping it is same-site
subsumption by absence: it removes no carrier and has no continuation label.

1. **Initialization:** every generated record is inserted before the test.
2. **Expansion closure:** all records of a nonempty category remain reachable.
3. **Prune preservation:** vacuous for the dropped group because it has no
   record carrier.
4. **Acceptance:** no acceptance can originate from an empty vector.

This acts after exact generation and before IDs are assigned, so IDs remain
dense and case tables are built from the same final category list. No
sentinel or stream ambiguity is introduced.

## Evidence and conclusion

The independent declarative universe in
`receipts/check_s1_j3_prune_universes.py` has exactly 125 nonempty category
specifications and matches the frozen keys under `--check`. Soundness itself
is direct and does not depend on that count.
