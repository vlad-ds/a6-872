# PRUNE CERTIFICATE — G2-P06-FIRST-STATE-QUOTIENT

**Verdict:** CERTIFIED  
**Category:** DIRECT (O7 symmetry quotient)  
**Scope:** S7/S8 full and deficient two-colour engines.

## Site and predicate

S7 `s7_full_search.cpp:43-50,121-123`; S8 `s8_full_search.cpp:43-50,121-123`; deficient engines initialize the same `A=123456`. Only carriers with first H start `A` are searched, while all 720 relative second-cut states are retained.

## Carrier schema and downstream reads

Incoming fully labelled permutations, class/loop incidence, weight boundaries, colour pattern, and component ports. Downstream reads all port endpoints and their derived class/loop masks.

## Corrected-schema proof

For every first state there is a unique symbol relabeling sending it to `A`. Relabeling preserves overlap weight, rotation classes, generator loops, incidence, deficiency, and colour order. It commutes with every expansion and acceptance test. The normalized representative is final-kept and all 720 relative orientations are enumerated. O7, not O6.

**Four obligations:** initialization selects the unique orbit representative;
expansion closure follows from relabel equivariance; prune preservation maps
every omitted labelled completion to that representative; acceptance is
invariant under the same relabeling.

## Evidence

Independent universe: all 720 permutations and all relabel maps, constructed without production cases in the dependency checker at lines 60–63. Transitivity and uniqueness follow directly from the six-symbol bijection.
