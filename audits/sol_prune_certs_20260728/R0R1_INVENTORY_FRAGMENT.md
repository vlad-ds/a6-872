# R0/R1 inventory fragment

The generic family was stopped at the failed terminal completeness gate, as
required. Sites already identified before that failure are recorded below;
no further provider or adapter sweep was performed.

| Certificate | Site | Category | Verdict |
|---|---|---|---|
| `certificates/P1-R0R1-COMPLETE-TYPE-GATE.md` | metadata/empty-stream terminal verdict | DIRECT | FAILED |
| `certificates/P4-R0-CLEAN-OVERLAP-GATES.md` | four clean support intersections | INV/DIRECT | INSUFFICIENT, halted |
| `certificates/P4-R0-PORT-WEIGHT-GATE.md` | exact declared physical joins | DIRECT | INSUFFICIENT, halted |
| `certificates/P4-R1-SCHEMA-SUPPORT-GATES.md` | anomaly record/support consistency | DIRECT/INV | INSUFFICIENT, halted |
| `certificates/P4-R1-OWNERSHIP-COLLISION-GATES.md` | clean/anomaly and cross-anomaly ownership | INV | INSUFFICIENT, halted |
| `certificates/P4-R1-OMEGA-BOUND.md` | forced boundary-omission budget | BND | INSUFFICIENT, halted |

Not inventoried after fail-stop: provider-specific generation prunes and
adapter-specific early exits below `r0_r1_known_adapters`. The generic family
cannot receive a complete certification until the terminal gate is repaired
and a fresh sweep begins.
