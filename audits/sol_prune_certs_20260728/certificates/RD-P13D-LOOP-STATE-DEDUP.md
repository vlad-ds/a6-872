# PRUNE CERTIFICATE — RD-P13D-LOOP-STATE-DEDUP

Verdict: CERTIFIED

Category: SUB

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `main`, object `unordered_map<LM,CM> nxt` and `nxt.emplace(nl,nc)`
at lines 93-97, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

Within one fixed outer `(D,missC)` and level, a next state is kept only on
the first insertion of exact loop mask `nl`. Equality compares all three
64-bit loop words. The stored value is the complete class mask `nc`. Hash
collisions are resolved by exact `LM::operator==`. First insertion is not an
extremal tie: all equal keys have equal full downstream state.

## Full state and all downstream reads

The incoming state is
`(fixed D, fixed missC, nl[3], nc[2], next_loop_count)`. Downstream reads
`nl`, `nc`, `D`, and `missC` for further attachment and final kernel
construction. For fixed `(D,missC,nl)`, `nc` is uniquely the union of the
five-class supports of all loops in `nl` with only `(D,missC)` removed.
Thus the key determines every downstream field.

## Corrected-schema obligations

1. Initialization: `nxt` is new for each fixed outer defect and level.
2. Expansion closure: every parent and every RD-P13C-admissible new loop is
   offered to `emplace`.
3. Prune preservation: equal loop masks in the same outer scope imply equal
   class masks and equal future attachment and acceptance languages. The
   kept state is a final-kept same-site full-state dominator by equality.
4. Acceptance: all downstream fields and emitted ports are functions of the
   retained full state, so a discarded duplicate cannot add a continuation.

## Composition

The dedup occurs after RD-P13C has formed the complete child state and before
the next expansion level. It does not cross different defects or levels.
Later support projection in RD-P13K is separate and is not used to justify
this exact-state substitution.
