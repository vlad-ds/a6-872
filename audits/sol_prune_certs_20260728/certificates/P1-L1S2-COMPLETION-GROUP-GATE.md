# PRUNE CERTIFICATE — P1-L1S2-COMPLETION-GROUP-GATE

**Verdict:** CERTIFIED  
**Category:** INV/DIRECT  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, beta-one branch only

## Site and exact enumeration

`solb/fixed_e_port_filter.py`, `cover_completion_generators`, lines
1154–1195, chooses every two-element subset of the five degree-two special
classes and every owner bit assignment for the other three. Iteration is
lexicographic `combinations` order then integer owner bits `0..7`; the exact
count is `C(5,2)2^3=80` per cover.

`replay_2/beta1_s2_j3/replay_beta1_s2_j3.py`, `census`, lines 187–261,
computes beta for all 140,480 identities, partitions each cover's completion
indices into ten consecutive eight-row owner-bit groups, requires one split
mask, owner bits exactly `0..7`, and homogeneous beta, and selects precisely
the 1,678 beta-one groups (13,424 identities).

## Full carrier and downstream reads

Incoming carrier:
`(cover_orbit, split_mask[5], owner_bits[3], selected_generators[122],
beta, entered_loop_count, component_count)`. The selected-generator tuple is
sorted and asserted to have size 122. Downstream rebuilds the full incidence
kernel and reads every selected generator; group scheduling reads only
`(cover_orbit, completion interval, split_mask)`, then regenerates the exact
rows.

## Four obligations

1. Initialization: the ten split masks and eight owner assignments form the
   full fixed-Lambda completion rectangle.
2. Expansion: every selected generator is retained in the regenerated
   completion; groups are disjoint and cover all 140,480 identities.
3. Prune: rows outside the selected groups have beta zero and belong to
   separate beta-zero branches. The beta-one branch drops no beta-one
   identity; the census asserts exact equality with the beta-one set.
4. Acceptance: each selected identity is validated by both closure engines,
   and the aggregate verifier requires the observed identity union to equal
   the independently regenerated 13,424-element beta-one set.

The gate is a branch partition, not a claim that beta-zero rows are
impossible.
