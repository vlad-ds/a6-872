# PRUNE CERTIFICATE — P3-L3-S10-FIXED-PORT-AND-WITNESS-STOP

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Identity

- Source: `s10_exact_kernel_search.py`
- Fixed starts and port weights: lines 56–61
- Per-candidate/chunk/pool early witness returns: lines 61, 63–68, 72–79

The carrier schema is the complete candidate, exact edge set, and full path
records. The exact predicates are required-start membership and both
exit-to-clean weights equal to three.

Every path record retains generator start, physical exit, and full edge path.
The exact candidate retains required starts `A,a2` and downstream clean starts.
A cover is rejected unless both required starts occur and both exit-to-clean
weights are exactly three.

Returning the first match is an existential SAT stop: the returned witness
contains candidate index/layout, `a2`, exact edge set, paths, and statistics.
`chunk_worker` and the pool stop only after such a witness. On the recorded
zero run no stop triggers and all 265 chunks complete despite unordered worker
completion.

## Four obligations

1. **Initialization:** every one-hole component enters complete cover search.
2. **Expansion closure:** all covers without a witness are exhausted; on zero,
   every candidate/chunk is exhausted.
3. **Prune preservation:** missing starts or wrong weights violate literal
   acceptance; a positive early stop already proves existence.
4. **Acceptance:** the retained witness contains all fields needed for
   independent replay.

The execution receipt reports 5,300 candidates, 1,279,816 components, 43,268
fixed-start covers, and zero four-port completions. It is a production census,
not an independent conformance receipt.
