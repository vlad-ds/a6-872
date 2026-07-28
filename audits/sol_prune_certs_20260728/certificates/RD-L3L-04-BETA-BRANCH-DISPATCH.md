# PRUNE CERTIFICATE — RD-L3L-04-BETA-BRANCH-DISPATCH

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT — declared proof dispatch  
**Owners/scope:** low-s l3 s1–s4; dispatch only

## Exact frozen identity

This certificate covers the mathematical partition by incidence cycle rank.
It does not recertify the external beta-one zero used by s3/s4.

| owner | frozen proof member and lines | owning branch entry |
|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/L3_S1_COMPLETE_OBSTRUCTION.md:15-35` | beta-zero `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp:83-84,102-103` |
| s2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/L3_S2_COMPLETE_OBSTRUCTION.md:15-60,64-84` | beta-one `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/cyclic/cyclic_kernel_catalog.py:59-80`; beta-zero `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp:90-101` |
| s3 | `l3_s3_final_release.zip::l3_s3_final_release/L3_S3_COMPLETE_OBSTRUCTION.md:11-25,145-155` | beta-zero `l3_s3_final_release.zip::l3_s3_final_release/run_all.py:39-64` and `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp:90-101`; beta-one is the explicit external premise at proof line 11 |
| s4 | `l3_s4_complete_release.zip::l3_s4_complete_release/L3_S4_COMPLETE_OBSTRUCTION.md:3-15,19-33,227-234` | beta-zero `l3_s4_complete_release.zip::l3_s4_complete_release/run_all.py:28-58` and `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp:90-101`; beta-one is the external premise at proof lines 5 and 15 |

## Exact predicate, full state, and future reads

The incoming carrier is
`(selected incidence edge set, component partition,{beta_H},beta,s,j,
B,kappa,block multiplicities)`, with
`beta=sum beta_H` computed from the full incidence graph. Dispatch keeps the
carrier in the branch with that exact beta:

- s1: `beta>0 => s>=beta+1`, so only beta zero is reachable;
- s2: only beta zero and beta one are reachable. Beta one consumes all
  surplus in one two-loop unicyclic component; beta zero has the tree shapes
  in `RD-L3L-03`;
- s3/s4: the frozen releases own beta zero; their proof files declare the
  independently eliminated beta-one branch as an incoming premise.

There is no tie or iteration order. Future beta-zero consumers read anomaly
prefix, deficiency, ports, complete masks, and layout resources. The s2
beta-one catalogue reads the full selected edge set, target beta/delta,
one-path cover, ports, and masks. The s3/s4 consumer never silently drops a
beta-one record: it is outside that executable's declared input frontier.

## Four obligations and composition

Every raw incidence graph initializes with a unique integer beta. Incidence
expansion updates beta exactly, and full-edge equality dedup preserves it.
The arithmetic above partitions every reachable carrier, so dispatch loses
none; the s1 positive-beta branch is invariant-impossible. Each executable
receives precisely its declared branch. Acceptance for the union follows
from acceptance in each branch plus the registered external beta-one
premises for s3/s4. Consequently PM for dispatch is certified. This file
must not be cited as a certificate of the external beta-one engines
themselves.
