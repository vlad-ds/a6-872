# PRUNE CERTIFICATE — P1-L2J1-LAYOUT-RESOURCE

**Verdict:** CERTIFIED  
**Category:** BND/INV  
**Owner/scope:** `cellclass:d4-l2j1-column`, four- and three-slot layouts

`five_hole_j1_obstruction.py`, `layouts`, lines 169–178, enumerates all four
ordered nonnegative budget shares summing to `D`, all nonempty `(budget,
length)` categories with a template, and retains exactly total length `N` and
nonempty mode rows. `three_slot_full_generic.py`, lines 13–19, and
`s1_d1_three_slot.py`, lines 13–21, do the analogous exact three-slot
enumeration. Carrier is the ordered slot specification tuple with total
budget/length and positional modes; downstream reads every slot position.
All compositions of the scalar totals are visited, missing categories have
empty exact chain language, and equality totals are required. Thus
initialization, expansion, prune preservation and acceptance all follow by
finite composition identities; slot order is never quotiented.
