# PRUNE CERTIFICATE — P1-J3-T4-LAYOUT-BOUND

**Verdict:** CERTIFIED  
**Category:** BND  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, branch where the two-loop
component `T` occupies four blocks

## Identity and predicate

Source:
`s1_j3_x0_complete_release/src/s1_j3_t4_search.cpp`, `main`, line 25.
Rather than generate arbitrary five-slot layouts, the search enumerates all
`0<=a<b<5` and assigns exact categories:

```text
selected slots: (B,L)=(2,7)
other slots:    (B,L)=(0,3)
endpoint IDs: 55/54 or 10/9
interior IDs: 53 or 8
```

Pair order is lexicographic, giving ten layouts. No tie or heuristic choice.

## Full state and downstream reads

Incoming state is the exact T4 kernel
`Ker4{ordered p[4],Mask{c0,c1,l0,l1,l2}}`, five ordered category IDs, clean
totals `D=4,N=23`, endpoint modes `(t,b,b,b,i)`, and immutable
catalogue/W3/relabeling tables. Downstream reads every kernel endpoint/mask,
all five category records, slot order, all record endpoints/masks, and exact
terminal class/loop support.

## Universal capacity proof

Every slot is adjacent to the full `d_T=0` anomaly and is endpoint-safe.
Under the independently declared endpoint category capacities, exact
deficiency four and 23 clean components have only the solution: two
deficiency-two length-seven slots and three full length-three slots.

1. **Initialization:** all exact T4 kernels reach the layout loop.
2. **Expansion closure:** every capacity-feasible ordered layout is one of the
   ten pairs.
3. **Prune preservation:** all other resource vectors have maximum attainable
   length below 23 or wrong exact deficiency.
4. **Acceptance:** all records in each of the ten category tuples are searched.

No later operation refunds deficiency or component count. Equality at both
totals is retained.

## Independent finite evidence

The independent checker enumerates the declarative category specification,
not builder output. It finds exactly ten layouts and the exact ten category-ID
tuples in `s1_j3_prune_universes.expected.json`. BND is certified.
