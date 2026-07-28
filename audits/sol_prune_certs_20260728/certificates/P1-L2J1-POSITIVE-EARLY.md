# PRUNE CERTIFICATE — P1-L2J1-POSITIVE-EARLY

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owner/scope:** `cellclass:d4-l2j1-column`, direct existential searches

`full_branch_early.py`, lines 15–76, and
`s1_family_search.py`, lines 244–295, optionally return after the first fully
formed completion. Before returning, exact seams, layout, component ports,
class masks and loop masks have all passed. The full carrier is the complete
ordered witness with all component and clean records. Downstream reads only
existence/SAT. All branches are explored until a witness exists; after one
exists, later branches cannot change the existential truth value. A negative
result is emitted only on complete exhaustion. Diagnostic first-witness order
has no mathematical role.
