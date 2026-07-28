# PRUNE CERTIFICATE — S8-P19A-ONECOLOUR-CAPACITY

**Verdict:** CERTIFIED  
**Category:** BND  
**Cell/branch:** S8 beta-0 one component repeated in three blocks.

## Site and predicate

`s8_j2_geometry.py:59-67`; proof `S8_J2_X0_OBSTRUCTION.md` §2. A full anomaly leaves 17 clean components for four safe slots with total deficiency two; maximum is `7+3+3+3=16`. Any anomalous deficiency only lowers clean budget. Reject on strict `16<17`.

## Carrier schema and downstream reads

Anomaly deficiency, clean budget, four safe slot modes, required clean count 17, and safe table `S=(3,4,7)`. Downstream reads only layout existence.

## Corrected-schema proof

The bound maximizes over every deficiency distribution and clean-chain completion, so it is universal. Strictness is correct. Exact residual enumeration independently returns zero layouts for anomaly deficiencies 0,1,2. Initialization, expansion closure, prune preservation, and acceptance are therefore all discharged.

## Evidence

S8 `run_all.py:15-35` and `verify_release.py:8-25` recompute `ONE 0/1/2 = 0`; dependency checker independently proves the safe table.

