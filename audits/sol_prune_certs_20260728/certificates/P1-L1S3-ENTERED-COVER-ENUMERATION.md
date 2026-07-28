# PRUNE CERTIFICATE — P1-L1S3-ENTERED-COVER-ENUMERATION

**Verdict:** CERTIFIED  
**Category:** BND/INV/SUB  
**Owner/scope:** `cellclass:d4-l1s3j3-delta2`, entered-cover producer before
the packet-key fail-stop

## Site and exact predicates

Release `delta2_l1_exact_boundary_portable_release.zip`, SHA-256
`d37d91016ba1e56345575517b0ba365c7108a680fbb259f1cc5d2c3779c84150`,
member `source/enumerate_entered_covers.py`:

- lines 19–40 count solutions to the exact 120-coordinate loop-incidence
  demand vector;
- lines 27–31 choose the nonzero class with fewest available loops and reject
  if fewer candidates exist than its remaining multiplicity;
- lines 34–39 enumerate every required-size candidate combination, reject
  coordinate overdraw, subtract its complete five-class incidence vector, and
  recurse;
- lines 44–63 replay the same branches, disallow reusing a selected loop,
  reject overdraw and zero-count suffixes;
- line 64 performs exact tuple `set` dedup after sorting each selected cover.

Pivot tie order is the exact tuple `(candidate count,-required count,class
ID,candidate list)`. It changes traversal order only.

## Full carrier and downstream reads

Incoming state is `(remaining[120],selected loop IDs,target[120],LP[144])`.
Kept carrier is the sorted selected-loop tuple. Downstream skeleton building
reads every loop ID and every loop's five classes; it reads no recursion
history.

## Four obligations

1. Initialization: `remaining` is the full fixed-excess target vector.
2. Expansion: the chosen pivot must be satisfied by exactly its remaining
   number of distinct selected loops; every such combination is tried.
3. Prune: candidate shortage, coordinate overdraw, loop reuse, and a suffix
   with exact completion count zero are impossible in a valid cover. Exact
   tuple duplicates have equal downstream language.
4. Acceptance: `remaining==0` emits exactly the selected cover, and final
   dedup retains a same-site equal tuple.

The proof is independent of the later digest-key substitution.
