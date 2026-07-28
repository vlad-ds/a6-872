# PRUNE CERTIFICATE — G2-P05A-BETA-J-CAPACITY

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** S7/S8 `beta=j=2` branches.

## Site and predicate

S7 dependency and S8 `two_three_hole_maxsplit_obstruction.py:212-229`. Reject when `kappa-a > cap_beta_j`, with `cap_beta_j=4*slots+3`. Strict `>` is used; equality would be retained.

## Carrier schema and downstream reads

Incoming `(D,e,l,s,j,x,beta,kappa,a,slots)` with `slots=a+1+x`. Downstream reads only whether the branch can contain the required `kappa-a` clean components.

## Corrected-schema proof

Initialization derives all accounting fields from the cell. There is no search replacement before this bound. The capacity is universal over every deficiency distribution and chain completion. If required components strictly exceed it, no completion exists. Acceptance requires all components, hence cannot survive the inequality. Iteration over cells does not affect the arithmetic.

**Four obligations:** initialization is the exact cell accounting; expansion
closure is vacuous at this pre-search site; prune preservation is the universal
capacity inequality; acceptance requires the component count that the bound
proves unattainable.

## Evidence

The standalone dependency checker enumerates all relevant `D in {2,3}`, `l`, and `j` rows and asserts the inequality at lines 214–227. Its frozen output is `two_three_hole_maxsplit_obstruction_output.json` in both releases.
