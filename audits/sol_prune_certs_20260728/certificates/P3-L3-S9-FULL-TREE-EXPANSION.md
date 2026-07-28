# PRUNE CERTIFICATE INDEX — P3-L3-S9-FULL-TREE-EXPANSION

**Index verdict:** CERTIFIED; each production prune has its own corrected-schema
certificate below.  
**Category:** INDEX  
**Scope:** `cellclass:d4-l3-s9`

## Frozen identity and common carrier

- Source:
  `solb/solb4_l3_s9_engine.py::expand_full_trees`, lines 528–583.
- Source SHA-256:
  `d2a078552289a00d699e242354175e78120713904b1446ca2c31560915daabf2`.
- Immutable input:
  `(eligible,root_loop,required_loop,loop_class_masks,max_loops)`.
- Frontier carrier at a fixed depth:
  `(size,selected_loops,selected_classes)`, where the latter two values are
  exact integer bitmasks.

`exact_r2`, lines 768–805, reads all three result fields:
`transition_states` and `depth_transition_states` for the exact census, and
every `(size,loop_mask)` in `components_by_size`. Each loop mask is converted
to its complete selected `(class_id,loop_id)` incidence set and sent to the
metric-cover consumer. No construction history is read downstream.

## One certificate per actual prune

| Program point | Category | Certificate | Verdict |
|---|---|---|---|
| unavailable root or required loop, lines 536–539 | DIRECT / INV | `certificates/P3-L3-S9-ELIGIBLE-ROOT-REQUIRED-GATE.md` | CERTIFIED |
| required-loop output gate, lines 548–556 | DIRECT / INV | `certificates/P3-L3-S9-REQUIRED-LOOP-OUTPUT-GATE.md` | CERTIFIED |
| exact ten-loop cap, lines 547 and 557–558 | BND | `certificates/P3-L3-S9-TEN-LOOP-CAP.md` | CERTIFIED |
| already-selected-loop skip, lines 562–564 | INV / DIRECT | `certificates/P3-L3-S9-USED-LOOP-SKIP.md` | CERTIFIED |
| unique-parent attachment gate, lines 565–567 | INV | `certificates/P3-L3-S9-UNIQUE-ATTACHMENT-GATE.md` | CERTIFIED |
| exact frontier-state dedup, lines 560 and 568–575 | SUB | `certificates/P3-L3-S9-FRONTIER-STATE-DEDUP.md` | CERTIFIED |

The `max_loops != 10` exception at lines 536–537 and the nine-depth assertion
at lines 577–578 are fail-closed interface/integrity guards, not search-frontier
prunes. Sorting at lines 548–553 controls serialization only and removes
nothing.
