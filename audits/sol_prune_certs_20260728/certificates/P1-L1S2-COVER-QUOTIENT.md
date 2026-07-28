# PRUNE CERTIFICATE — P1-L1S2-COVER-QUOTIENT

**Verdict:** CERTIFIED  
**Category:** O7  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, beta-one fixed-Lambda replay

## Site, predicate, and order

`solb/fixed_e_port_filter.py`, `quotient_cover_representatives`, lines
251–268. The incoming frontier is the exact tuple of 8,780 sorted 25-loop
covers and the five explicitly constructed Lambda-stabilizer actions. While
`unseen` is nonempty, the lexicographically least seed is chosen; the complete
five-image orbit is formed; the code requires cardinality five and containment
in the input census; the least orbit member is retained; all orbit members are
removed. Representatives are finally sorted, and cardinality 1,756 is
required.

## Full carrier and downstream language

The carrier is `(cover[25], fixed Lambda loop, five symbol actions)`.
Downstream reads every loop ID in `cover` to construct all 80 selected
incidence completions, their exact kernels, and their DP languages. It reads
no original row index. The symbol action bijectively relabels permutations,
classes, loops, incidences, proper/improper moves, ports, and final seams.

## Four obligations and O7

1. Initialization: all 8,780 covers are in `unseen`.
2. Expansion: every cover is assigned to its full five-element stabilizer
   orbit; the assertions fail closed if the orbit is incomplete.
3. Prune: each removed cover is the relabel image of the final-kept minimum
   representative at this same site.
4. Acceptance: relabeling transports every completion and accepting DP route
   bijectively.
5. O7: the five actions stabilize the fixed Lambda loop, so they preserve the
   branch boundary rather than mapping to another owner.

The equivalence is universal and exact; representative iteration order only
selects the canonical name.
