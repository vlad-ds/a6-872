# PRUNE CERTIFICATE — RD-P17-S2-PORT-ONLY-RELAXATION

**Verdict:** CERTIFIED  
**Category:** DIRECT / SUB  
**Owner:** `cellclass:d4-s2j2-twocolour`

## Site and projection

`pro/theorems/s2_j2_x1_release/build_search_data.py:49-54` forms, for each
exact anomaly deficiency, the union of all ordered two-block port tuples
across one-, two-, and three-loop exact catalogues, then drops anomaly
class/loop masks. `s2_j2_port_search.cpp:21,47` reads and transports only
those ports. Production `run_complete.py:33-36` sets `FULLREQ=false` on all
deficient branches. On the full/full branch it sets `FULLREQ=true` and
reconstructs the mandatory boundary-loop support at lines 29-35 and 56.

## Full state and downstream reads

Before projection a kernel record is
`(loop_count,deficiency,ordered ports,class_mask,loop_mask)`. After projection
the deficient-branch consumer reads only ordered ports for chronological seam
queries. It deliberately imposes no hidden-support predicate. The full branch
additionally reads support derived solely from the two physical block starts.

## Corrected-schema proof

For every real deficient component, its ordered ports occur in the union.
Erasing loop count and support can only identify more records and admit
additional joins; it cannot remove the projected port carrier. Equal port
tuples are final-kept by the Python set and have equal behavior in the
support-free consumer.

For a full component, every boundary-loop incidence derived from a physical
block start is mandatory in all completions; adding that subset is an INV
filter already certified by RD-P11. Other hidden support remains erased.

Initialization maps each exact record to its port tuple. Expansion transports
every port under the exact symbol action. Prune preservation uses the kept
equal-port record in a strict superset language. Acceptance of ZERO occurs
only after that larger language is exhausted.

