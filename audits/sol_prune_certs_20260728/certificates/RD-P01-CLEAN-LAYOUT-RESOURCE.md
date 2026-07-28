# PRUNE CERTIFICATE — RD-P01-CLEAN-LAYOUT-RESOURCE

**Verdict:** CERTIFIED  
**Category:** BND / DIRECT  
**Owners:** `cellclass:d4-l2s1j2-metric`,
`cellclass:d4-l2s2j2-column-end`, and
`cellclass:d4-s1j2-twocolour` through `cellclass:d4-s4j2-twocolour`

## Identity and predicate

Production sources are the `layouts` recurrences in:

- `s1_j2_x0_complete_release_v2.zip!/build_cases.py:8-20`;
- `s2_j2_x0_complete_release.zip!/src/build_cases.py:8-20`;
- `pro/theorems/s2_j2_x1_release/geometry_s2.py:39-62`;
- `pro/theorems/s3_j2_x1_release/s3_j2_geometry.py:39-62`; and
- `pro/theorems/s4_j2_maxsplit_release/s4_j2_two_colour_relax.py:111-119`
  through its byte-identical `j2geom.layouts`.

At slot `i`, state `(i,rb,rn,a)` is expanded over every admissible exact
category `(b,L,mode)`, with `0 <= b <= rb`, and is dropped if `L>rn`.
The l2 releases also take the explicit empty-slot branch before every
nonempty category. A terminal state is kept exactly when `rb=rn=0`.

## Full state and downstream reads

The full incoming state is ordered slot index, remaining clean deficiency,
remaining clean-component count, ordered category tuple, endpoint mode, the
ordered anomaly word, anomaly deficiencies, and the location of the unique
weight-4 boundary. Consumers read every ordered category ID (including `-1`
or an explicit empty region), the word, both deficiencies, endpoint modes,
and W3/W4 boundary placement.

## Corrected-schema proof

The carrier relation is identity on the recurrence state. Deficiency and
component count are nonnegative exact resources; later slots cannot refund
either. Therefore `L>rn` has no completion. The terminal equalities are the
declared exact cell stratum. Empty slots are retained positionally, including
all five chronological two-colour regions.

1. Initialization starts at the exact cell totals.
2. Expansion tries the empty choice where allowed and every exact category
   within the remaining resources.
3. Prune preservation is the universal nonrefund bound; equality is kept.
4. Acceptance consumes only terminal states with both resources exhausted.

Iteration order affects output order only. No generator-under-test finite
universe is used for this proof.

