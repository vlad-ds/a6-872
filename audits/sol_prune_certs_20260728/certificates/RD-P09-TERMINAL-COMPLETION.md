# PRUNE CERTIFICATE — RD-P09-TERMINAL-COMPLETION

**Verdict:** CERTIFIED  
**Category:** INV / BND / O7  
**Owners:** l2 s1/s2 and s1 twocolour exact-terminal branches

## Sites and predicates

- l2 s1 `compact_one_search.cpp:31-32` and
  `compact_two_all.cpp:26-29,31-59`: all 120 classes and exactly 26 loop
  vertices;
- l2 s2 `compact_one_complete.cpp:31-32` and
  `compact_two_complete.cpp:30-34`: exact loop count plus a recursive
  completion by the declared number of unexposed full singleton loops;
- s1 twocolour `s1_j2_x1_two_colour.py:96-101,124-130`.

The recursive s2 completion drops when
`popclasses(m)+4*left < 120`, tries each unused loop whose class support
intersects the current union in exactly one class, and uses increasing loop
IDs.

## Full state and downstream reads

Terminal state is exact accumulated class/loop masks, the number of remaining
clean singleton components, and the immutable five-class support of every
loop. The s1 twocolour state also records whether either repeated component
has two loop vertices. No later field is read after this terminal predicate.

## Proof

Every remaining full singleton tree loop adds exactly four new classes: five
incidences and exactly one attachment to the existing connected support.
Thus the `+4*left` test is a universal upper bound; strict `<120` is correct.
Increasing loop ID is an O7 quotient over the unordered set of remaining
loops. Exact full-class and loop-count tests are acceptance invariants.

1. **Initialization:** the site receives the exact visible union and remaining
   loop count.
2. **Expansion closure:** every unused one-class-attaching loop is tried.
3. **Prune preservation:** a failed `+4*left` bound cannot be refunded, while
   the increasing-ID representative retains every unordered completion.
4. **Acceptance:** full coverage with exactly 26 loop vertices is the terminal
   predicate.

In the s1 twocolour singleton/singleton branch, the four missing classes are
exactly the one remaining tree loop outside an already owned attachment
class.
