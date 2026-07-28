# PRUNE CERTIFICATE — S7-P13-FULL-DEFICIENT-R1

**Verdict:** CERTIFIED  
**Category:** INV  
**Cell/branch:** S7 beta-0 full/one-hole and full/three-hole.

## Site and predicate

`s7_full_def_search.cpp:20-33`, especially `defOK` line 22. Reject if a unique deficient boundary loop is already owned, any mandatory start class is owned, or boundary conflict `omega > d`; equality `omega==d` is retained. Same-loop starts count the loop once. `defOK` is rerun after every monotone mask extension.

## Carrier schema and downstream reads

Incoming chronological deficient `starts[]`, clean `Mask`, exact full-component mask, deficiency `d`, and loop/class tables. Search additionally retains case pattern, all region records/endpoints, and exact H ports. Downstream reads every start, all mask words, and `d`.

## Corrected-schema proof

Initialization uses no starts/clean ownership. Expansion appends every newly exposed deficient start and unions exact clean masks before checking. Loop/class ownership and `omega` are monotone, so a failure holds for every completion; arbitrary deficient exits and omitted hidden support enlarge the carrier universe. Acceptance calls the same invariant at the final mask. Production order therefore preserves all four obligations.

**Four obligations:** initialization has the empty monotone carrier; expansion
closure records every start/mask; prune preservation is the strict monotone
R1 invariant; acceptance reruns that invariant on the final carrier.

## Evidence

Independent parse shows every S7 `(0,1)` and `(0,3)` case has all five regions nonempty, so this engine's empty helper behavior is unreachable. Frozen logs cover all 720 full cuts and report zero final carriers.
