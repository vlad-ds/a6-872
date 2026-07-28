# PRUNE CERTIFICATE — P1-L2J1-HASH-EXACT-COMPLEMENT-SCOPE

**Verdict:** FAILED  
**Category:** INV  
**Owner/scope:** `cellclass:d4-l2j1-column`, s=1, beta=0,
`Delta_A=0`, four-slot `s1_full_hash.py` family only

## Identity, source, and production order

Immutable release:
`incoming/releases/l2_j1_column_release.zip`, SHA-256
`88658bc9fd300a6708266578321c8fc30cc147e15688af5a2d61f782c4f85b3d`.

Archive member `l2_j1_column_release/s1_full_hash.py`:

- line 10 constructs `K = tuple(SING[0]) + tuple(TWO[0])`, namely four
  five-class singleton kernels followed by 135 nine-class two-loop kernels;
- `pairset`, lines 13–20, keeps exact pair unions
  `(class_mask, loop_mask)` after component/within-pair disjointness;
- `has_join`, lines 21–29, sets `target = ALL ^ cmA`, then for each left
  carrier computes `need = target ^ left_class_mask` and consults only
  `right_by_class_mask[need]`;
- `kernel`, lines 31–63, invokes that join for every pre/mid/post layout and
  returns on the first positive join;
- the CLI at lines 64–68 defaults `start=0`, `end=len(K)`, therefore applies
  the join to all 139 kernels and stops the whole invocation at the first
  positive kernel.

The exact drop predicate for a right carrier `r=(rcm,rlm)` at a fixed left
carrier `l=(lcm,llm)` is

```text
rcm != (ALL ^ cmA) ^ lcm.
```

Every such right carrier is absent from the lookup, regardless of loop-mask
compatibility. Class masks are subsets of `ALL ^ cmA` before the join, so the
XOR is set difference in the intended two-loop stratum. Python set iteration
controls only witness order; it does not repair the excluded key classes.

## Full incoming carrier and downstream reads

The kernel carrier is

```text
Krec = (
  ports=((a1,u1),(a2,u2)),
  cmA: 120-bit selected-class support of repeated A,
  lmA: 144-bit entered-loop support of repeated A
)
```

with either:

- singleton full A: `popcount(cmA)=5`, one loop; or
- two-loop full tree A: `popcount(cmA)=9`, two loops.

For each ordered `(location,layout)`, upstream construction produces:

```text
L,R = sets of (
  clean_class_union: 120-bit mask,
  clean_loop_union: 144-bit mask
)
```

Each element is the exact union of two ordered clean interval-chain records.
Each underlying record has `(category=(B,L,mode), ordered macro chain,
start, exit, class union, loop set)`. Port-weight filters, endpoint modes,
and class/loop disjointness against A and within each pair have already been
applied.

The actual downstream acceptance language reads:

1. the physical ports encoded by the pre/mid/post constructors;
2. pairwise class-mask disjointness across A and all four clean chains;
3. pairwise loop-mask disjointness across A and all four clean chains.

It does not generally require the four clean chains to occupy the exact class
complement of A. The exact-complement equality is an additional derived
invariant only for the 135 nine-class two-loop kernels.

## Corrected-schema obligations

1. **Initialization — satisfied.** `pairset` receives the complete record
   lists for its fixed location/layout and inserts every pair that is
   disjoint from A and internally disjoint.
2. **Expansion closure — satisfied before the failing site.** Every `L` and
   `R` carrier retains the complete downstream-read class and loop unions.
3. **Prune preservation — FAILED on the distributed domain.** For a
   nine-class two-loop A, the 24 clean-loop incidence count gives 111 clean
   classes; disjointness with A forces
   `Lcm | Rcm = ALL ^ cmA`, so the exact-key lookup is valid. For a
   five-class singleton A this counting identity is absent: the clean
   decomposition may contain a hidden two-loop clean component, and
   disjointness does not imply the exact-complement equality. A dropped
   right carrier with a different class mask has no same-site final-kept
   dominator and no proved equal downstream language.
4. **Acceptance — not preserved by this implementation as scoped.** The
   direct singleton acceptance predicate is pairwise class/loop
   disjointness, while `has_join` adds an unjustified exact-union condition.

No tie convention or later replacement repairs obligation 3: excluded right
mask buckets are never visited.

## Independent evidence and bounded rescue

The clean-room replay at
`replay_1/evidence/l2_j1/independent_engine.py` has SHA-256
`02fa0da2790320245c7cb83924f4326b7cbc64a54ced0ef42ffab5a738f5c230`.
Its comparison receipt
`replay_1/evidence/l2_j1/comparison.json` has SHA-256
`44ec7ea2139f9ff1a7ebb3922e2f43b651852084a94f1e8c186f14ea1f71084a`,
reports `all_pass=true` over 120 checks, and records this exact default-range
defect in `defects[0]`.

That receipt also binds the two non-rehabilitating rescue surfaces:

- the intended hash stratum `[4,139)` was independently regenerated for all
  135 nine-class two-loop kernels, where the complement theorem applies;
- all four singleton kernels were independently checked by the direct
  pairwise-disjoint engine corresponding to `s1_full_parallel.py`.

Therefore this failed site does not itself exhibit a cell counterexample and
does not reopen the cell while both rescue receipts remain bound. It does
mean the distributed default `[0,139)` invocation is unsound as a prune
engine and must receive no proof credit. The `s1_full_hash` family is
fail-stopped here; no later site in that invocation is certified.
