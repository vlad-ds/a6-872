# PRUNE CERTIFICATE — RD-P12-ONEHOLE-OMEGA

**Verdict:** CERTIFIED  
**Category:** BND / INV  
**Owners:** `cellclass:d4-s3j2-twocolour` and
`cellclass:d4-s4j2-twocolour`

## Site and predicate

The two exact sites are:

- `pro/theorems/s3_j2_x1_release/s3_j2_search_onehole.cpp`, SHA-256
  `bc26df5db47bb12071e49ef652f9245c36ab5e47cc6e14df264d5b710c1b4fe1`,
  `obligations` line 60, `partial_pass` lines 61-82,
  `mandatory_pass` line 84, and `search_case` lines 86-89;
- `pro/theorems/s4_j2_maxsplit_release/s4_search_onehole.cpp`, SHA-256
  `43189bf0d28cbf4f8c9ba9bef24ece65f4687f0af6a8419775bab42248d3ca06`,
  the same named functions and line ranges 60, 61-82, 84, and 86-89.

`partial_pass` derives the unique boundary loops and mandatory block-start
classes. For a component of deficiency `d`, it rejects when the number
`omega` of boundary-loop incidences already owned by clean or other
mandatory support is greater than `d`. It also rejects loop ownership and
mandatory-start-class collisions. The predicate is rerun after every region
and after K instantiation. Cases, normalized orientations, regions and
records are visited in source order; no score or tie choice is used.

## Full state and downstream reads

State contains ordered anomaly ports; deduplicated boundary loops; every
mandatory start `(loop,class)`; exact deficiency; current clean masks; and,
when present, the other component's boundary obligations. Downstream reads
all of these fields.

## Bound proof

A deficiency-`d` component can omit only `d` of the five incidences per
selected boundary loop in this one-hole scope. Any class already owned by a
different component must be omitted here. Hence `omega>d` is impossible for
every hidden completion; equality is correctly retained. A physical block
start itself cannot be omitted, explaining the separate strict collision
test.

1. **Initialization:** check H before recursion.
2. **Expansion closure:** recheck after each monotone mask union and K
   selection.
3. **Prune preservation:** a failed omega bound cannot be refunded, and no
   earlier replacement loses exact masks or starts.
4. **Acceptance:** rerun the predicate at the completed visible route.
