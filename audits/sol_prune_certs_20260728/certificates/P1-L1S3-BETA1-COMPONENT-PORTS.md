# PRUNE CERTIFICATE — P1-L1S3-BETA1-COMPONENT-PORTS

**Verdict:** CERTIFIED  
**Category:** INV/SUB/DIRECT  
**Owner/scope:** `cellclass:d4-l1s3j3-delta2`, beta-one local full-component
branch

## Site and exact predicates

`source/test_beta1_ports_one.py`, `component_ports`, lines 59–91:

- builds one exact start arc for every selected incidence and its cyclic
  within-class endpoint;
- starts a DFS at every arc;
- offers both the proper `tau2` target and improper two-shift target, removing
  only a duplicate physical target;
- requires an unused target arc;
- for proper moves requires exactly one of class completion and new-loop
  entry; for improper moves requires incomplete class and new-loop entry;
- emits a port pair only after every arc is used, into an exact set.

Start iteration follows dictionary insertion order from sorted incidence
edges; move order is proper then improper. These affect witness order only.

## Full carrier and downstream reads

DFS carrier:
`(exact incidence edges,start arc,current arc,used arcs,seen loops,class-use
counter,total incidences per class,exact cyclic endpoints)`. Kept record is
the exact `(first physical start,last physical endpoint)` pair. The local
obstruction reads only whether this set is empty.

## Four obligations

1. Initialization: every possible first arc is tried.
2. Expansion: both legal physical transition types and every exact target are
   offered.
3. Prune: used-target, class/loop increment, and completion predicates are
   precisely the metric-trail invariants. Duplicate physical targets have
   identical successor states and a final-kept same-site representative.
4. Acceptance: emission requires a single trail using every selected
   incidence exactly once and exposes its exact ports.

The source replay finds an empty port set for all 360+8,160 kernels. This
branch never consumes the beta-zero digest table.
