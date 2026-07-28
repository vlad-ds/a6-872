# PRUNE CERTIFICATE — RD-P03-ENDPOINT-FOURFULL

**Verdict:** CERTIFIED  
**Category:** INV  
**Owners:** all six Risk-D owner rows in `RISK_D_TWOCOLOR_FRAGMENT.md`

## Site and predicate

The packed sites are byte-identical at SHA-256
`c25fef0e7ea2957ffc32c8c2c84068c881dd817915f98f72c58ed34c0ac9ca5c`:

- `s1_j2_x0_complete_release_v2.zip::
  s1_j2_x0_complete_release_v2/build_compact.cpp`, `modeok` line 5 and
  its `main` call at line 6;
- `s2_j2_x0_complete_release.zip::
  s2_j2_x0_complete_release/src/build_compact.cpp`, the same function and
  lines.

The archive hashes are
`68161b1770f21e51d1a7303a629fac485061ab9828fd641b98cad6a93ef48037`
and
`8225cc4b4b45a4515fb24cea46cec247575328f6cd27939f34e7d1c09d46e6b9`,
respectively.

For each exact twocolour file
`pro/theorems/{s1_j2_two_colour_release,s2_j2_x1_release,
s3_j2_x1_release,s4_j2_maxsplit_release}/five_hole_j1_obstruction.py`,
SHA-256
`19348c796e9904c42bb6858d88fd2dcdffc96dcddf9ae88acadbc850027ed616`,
the production sites are `endfull` lines 105-110, `mode_ok` lines 112-114,
and `templ_mode` lines 116-118.

These sites count the initial and terminal runs of `q=0` macros. They reject
`a>=4` when mode is `i` or `b`, and reject `b>=4` when mode is `t` or `b`.
Chains remain in deterministic template order and the predicate is boolean;
there is no score or tie-breaking.

## State and downstream fields

Incoming state is the complete ordered macro chain with every `q`, plus the
endpoint mode recording whether an anomalous occurrence abuts that end.
Downstream records retain mode and the physical first/last ports; no later
replacement changes macro order.

## Corrected-schema proof

The incoming-frontier invariant is the verified forward/reverse four-full
wall: four consecutive full clean macros adjacent to the relevant anomalous
boundary force more omitted incidence support than the cell budget permits.

Initialization and expansion preserve ordered `q` values. The endpoint test
runs only after the complete chain exists. A rejected run violates the wall
for every downstream relabeling and completion, so no carrier is lost.
Acceptance uses the same endpoint mode. Exactly three full macros remain
live; the non-strict `>=4` comparison matches the theorem.

This is an invariant prune, not a claim that all four-full runs are globally
impossible outside the declared endpoint scope.
