# PRUNE CERTIFICATE — G2-P03-RECORD-IDENTITY

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** S7/S8 labelled clean-chain record catalogue.

## Site and predicate

Common `five_hole_j1_obstruction.py`, `all_records`, lines 157–164. Drop a transformed instance only when its complete ordered transformed macro-id tuple `tc` is already in `seen`; the first encountered identical tuple is final-kept. Loop order is template order then relabel index `0..719`.

## Carrier schema and downstream reads

Incoming `(spec,mode,template_index,relabel_index,tc)` where `tc` is the full ordered macro sequence. Downstream reads only `chain_rec(tc)=(chain,start,exit,union,loopset)`.

## Corrected-schema proof

Initialization starts with empty `seen`. Expansion computes `tc` before comparison. The dominator is a final-kept, same-site carrier with byte-for-byte equal `tc`; therefore every downstream-read field is equal. Later insertions never evict it. Acceptance depends only on `chain_rec(tc)`, so it is preserved. This is exact identity, not hash-only equality or projected dominance.

**Four obligations:** initialization starts with no representative; expansion
closure inserts the first exact tuple; prune preservation uses that final-kept
same-site tuple; acceptance reads an identical derived record.

## Evidence

The 720 relabel maps are constructed over the independently specified permutation universe at lines 95–103. The common file is byte-identical in S7 and S8 releases.
