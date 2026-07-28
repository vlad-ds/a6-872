# PRUNE CERTIFICATE — P1-J3-SK-EXCHANGE

**Verdict:** CERTIFIED  
**Category:** O7  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, true three-colour
`T^2S^2K^2` branch

## Identity and quotient

Source:
`s1_j3_x0_complete_release/src/run_three_color_chunk.py`, lines 4–6.
The code forms the sorted set of all permutations of `TTSSKK` and retains a
word exactly when `word.index("S") < word.index("K")`. It independently loops
every ordered deficiency triple
`0<=dT<=4, 0<=dS,dK<=3, dT+dS+dK<=4`. Jobs are then indexed in that product
order and split into exact intervals `[0,500)`, `[500,1000)`,
`[1000,1485)`.

## Full state and downstream reads

The quotient state is
`(dT,dS,dK,ordered six-letter pattern)`. Each colour later owns a
`Ker{two ordered path endpoints,Mask{c0,c1,l0,l1,l2}}`; layouts carry seven
ordered optional clean slots, category `B,L,mode`, record endpoints/masks, and
remaining exact resources. The search distinguishes all of these fields.

## O7 proof and four obligations

The two singleton anomalous colours S and K have identical structural type.
Swapping their labels is an involutive symmetry with no fixed labelled word;
it also swaps `dS,dK` and their complete kernels/masks. Choosing the label of
the first occurring singleton as S gives exactly one representative per
orbit.

1. **Initialization:** every labelled word/triple is in an S/K orbit.
2. **Expansion closure:** relabeling transports every component kernel,
   layout mode, seam, and mask operation.
3. **Prune preservation/O7:** the retained first-occurrence representative
   has an isomorphic continuation language.
4. **Acceptance:** exact coverage is label-invariant.

This quotient composes with the later S6 normalization because the two
actions commute on colour identity versus underlying symbols. No projected
field is dropped.

## Independent evidence

The independent literal product checker finds 45 representatives, 33
deficiency triples, and 1,485 jobs. The frozen verifier requires every job
index exactly once. O7 is certified and is not an O6 prune.
