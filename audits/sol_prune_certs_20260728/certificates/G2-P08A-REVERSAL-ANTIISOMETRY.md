# PRUNE CERTIFICATE — G2-P08A-REVERSAL-ANTIISOMETRY

**Verdict:** CERTIFIED  
**Category:** DIRECT (O7 symmetry quotient)  
**Scope:** S7/S8 reversal-routed deficient/full branches.

## Site and predicate

S7/S8 `verify_reversal.py:25-43`. Quotient uses reversal only after proving
`weight(u,v)==weight(rev(v),rev(u))`, generator-loop reflection, class compatibility, and bijection of incidence flags.

## Carrier schema and downstream reads

Incoming ordered permutation pair, rotation class, generator loop, incidence flag, and full path order. Downstream reads all of those structures through weights and mask construction.

## Corrected-schema proof

Reversal is initialized on every permutation, maps every expansion edge anti-isometrically, and bijects all incidence carriers. A reversed rejected/accepted carrier has exactly the reversed completion/acceptance status. No canonical-only assumption is used. O7 is discharged over the whole finite universe.

**Four obligations:** initialization is a bijection on all states; expansion
closure is the checked anti-isometry; prune preservation maps every completion
bijectively; acceptance is preserved after chronological reversal.

## Evidence

Independent check, not using release data, covered 720 states, all 518,400 ordered pairs, and 720 incidence flags. Frozen receipts are S7/S8 `reversal_output.json`, each requiring `anti_isometry_pairs_checked=518400`.
