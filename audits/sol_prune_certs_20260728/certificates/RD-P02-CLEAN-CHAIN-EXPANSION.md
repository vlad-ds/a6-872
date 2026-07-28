# PRUNE CERTIFICATE — RD-P02-CLEAN-CHAIN-EXPANSION

**Verdict:** CERTIFIED  
**Category:** BND / INV  
**Owners:** all six Risk-D owner rows in `RISK_D_TWOCOLOR_FRAGMENT.md`

## Site and exact predicate

The two packed producers are byte-identical at SHA-256
`c25fef0e7ea2957ffc32c8c2c84068c881dd817915f98f72c58ed34c0ac9ca5c`:

- archive `s1_j2_x0_complete_release_v2.zip` (SHA-256
  `68161b1770f21e51d1a7303a629fac485061ab9828fd641b98cad6a93ef48037`),
  member `s1_j2_x0_complete_release_v2/build_compact.cpp`, function
  `templ`, line 5, serialized by `main`, line 6;
- archive `s2_j2_x0_complete_release.zip` (SHA-256
  `8225cc4b4b45a4515fb24cea46cec247575328f6cd27939f34e7d1c09d46e6b9`),
  member `s2_j2_x0_complete_release/src/build_compact.cpp`, the same
  function and lines.

Each of the four exact twocolour directories
`pro/theorems/{s1_j2_two_colour_release,s2_j2_x1_release,
s3_j2_x1_release,s4_j2_maxsplit_release}` contains:

- `five_hole_j1_obstruction.py`, SHA-256
  `19348c796e9904c42bb6858d88fd2dcdffc96dcddf9ae88acadbc850027ed616`,
  `interval_macro` lines 54-65 and `chain_templates` lines 69-86; and
- `s1_family_search.py`, SHA-256
  `6a89e4878b84856c5d06b4f8e58805055cac088727120a255ab4b592acc773cd`,
  `chain_templates` lines 140-162 and `chain_instances` lines 168-180.

For partial chain `(path,current,used,b)` and candidate macro `m`, production
drops exactly when `b+m.q>B` or `used` intersects `m.cm`; it emits at depth
`L` exactly when `b==B`. Roots try every `q=0..4` with `q<=B`. Seam
successors are enumerated from the exact `O(current)=I(next)` index. Roots,
adjacency lists, relabelings and records are visited in their stored or
ascending integer order; only full-tuple equality dedup in
`chain_instances` selects a representative, so there is no score or
extremal tie.

## Full carrier and downstream reads

The raw state is
`(B,L,mode,path,current,z,q,start,exit,loop,I,O,class_mask,loop_mask,b)`.
Serialization retains exact `(B,L,mode)`, ordered first/last ports, the
120-bit class mask, and 144-bit loop mask. Every later consumer reads only
those fields for relabeling, seam weights, support disjointness, and terminal
coverage; raw construction history is not read.

## Four obligations

The relation maps a raw clean-chain prefix to the identical producer state.

1. **Initialization:** every legal root is initialized.
2. Every exact seam successor is expanded unless it already exceeds the
   exact budget or repeats a selected class.
3. Both failures are monotone: deficiency is nonnegative and a selected
   class cannot become unselected. Hence every rejected prefix has empty
   completion language.
4. Every length-`L`, budget-`B` prefix reaches serialization.

The code uses strict `>`; equality remains live. There is no representative
selection or polarity reversal.
