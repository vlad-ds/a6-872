# PRUNE CERTIFICATE — P1-J3-KERNEL-LOOPPAIR

**Verdict:** CERTIFIED  
**Category:** INV  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, beta-zero component kernels
for `(3,1,1,4,3,0,0)`

## Identity and predicate

Source:
`s1_j3_x0_complete_release/src/build_component_kernel.cpp`, `build`, line 6.
For a two-loop component, unordered loop pairs are visited lexicographically
as `a=0..143`, `b=a+1..143`. The code counts shared rotation classes and
keeps a pair iff `r==1 || r==2`. One-loop inputs enumerate every loop and do
not use this prune.

## Full state and downstream reads

Input comprises exact `(nloops,kpaths,deficiency)`, the two loop IDs, their
five class supports `LC[loop]`, and immutable
`GEN,pl,pc,corder,sh,ush,t2`. Later generation reads every selected
incidence `(class,loop)`, transition endpoints, and path order. Packed output
is `Ker{ordered p[2*kpaths]:uint16,Mask{c0,c1,l0,l1,l2}}`; every packed field
is read by later seams, relabeling, disjointness, and acceptance.

## Invariant proof and four obligations

A connected incidence tree with two loop vertices must select a class
incident to both loops, so the underlying supports must intersect. An
independent enumeration of the immutable 144 loop masks gives all 10,296
unordered pairs:

```text
intersection 0: 8,856
intersection 1: 1,080
intersection 2:   360
maximum:             2
```

Thus `r==1||r==2` is exactly `r>=1` on this universe; no `r>2` pair is lost.

1. **Initialization:** all one-loop choices and all unordered two-loop pairs
   enter this site.
2. **Expansion closure:** every pair capable of a connected selected tree is
   retained.
3. **Prune preservation:** a live beta-zero carrier necessarily has `r>=1`.
4. **Acceptance:** retained pairs undergo complete selected-edge/path-cover
   enumeration.

No earlier quotient changes loop supports. The predicate precedes deficiency
subset enumeration, so its proof does not assume the later tree filter.

## Independent evidence

`receipts/check_s1_j3_prune_universes.py --check` constructs the pair universe
directly from all immutable loop masks and imports no production source. Its
expected receipt is `s1_j3_prune_universes.expected.json`. The INV certificate
therefore holds.
