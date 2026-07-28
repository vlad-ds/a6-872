# PRUNE CERTIFICATE — RD-P11-FULL-BOUNDARY-OBLIGATION

**Verdict:** CERTIFIED  
**Category:** INV  
**Owners:** `cellclass:d4-s2j2-twocolour`,
`cellclass:d4-s3j2-twocolour`, and `cellclass:d4-s4j2-twocolour`

## Sites and predicate

- s2 x1:
  `pro/theorems/s2_j2_x1_release/s2_j2_port_search.cpp`, SHA-256
  `ec9f6d0609a8303a65a9da9a52512278489da6e2342a4e7c33d46130e451d84e`,
  `initDesign` lines 29-34, `reqFull` line 35, `suffixQ` lines 51-71
  (especially line 56), and `searchCase` lines 75-84 (especially line 78);
- s3 x1:
  `pro/theorems/s3_j2_x1_release/s3_j2_search_full.cpp`, SHA-256
  `e0be646d277944f562aa74e97473094ae3008789243a0b2cb68d580dd9feb5f1`,
  `obligations` line 55, `full_ob_mask` line 57, `mandatory_pass`
  lines 58-72, and `search_case` lines 74-113;
- s4 x1:
  `pro/theorems/s4_j2_maxsplit_release/s4_search_full.cpp`, SHA-256
  `32191ae327049da1de34d85046e758d5560f0bf903d7cb77f757fd7aa879bcef`,
  the same named functions and line ranges 55, 57, 58-72, and 74-113.

For each physical block start the code derives its boundary loop and class.
A full boundary loop contributes its loop vertex and all five incident
classes. Candidates are rejected on H/K loop collision, collision with clean
support, collision of the two full supports, or ownership of a mandatory
block-start incidence by another record. Cases, normalized orientations,
regions and records are visited in source order; the predicates are boolean
and have no tie representative.

## Full state and downstream reads

State is both ordered anomaly port pairs; derived start `(loop,class)` pairs;
the exact loop-to-five-classes table; accumulated clean class/loop masks; and
both full-support masks. Downstream reads the ports for seams and every mask
for disjointness.

## Four obligations

A full component necessarily selects every incidence of each boundary loop.

1. **Initialization:** derive the obligation before any clean join.
2. **Expansion closure:** union every new clean mask and recheck it.
3. **Prune preservation:** support ownership is monotone, so a collision
   persists in every completion.
4. **Acceptance:** the terminal path either calls the same predicate or
   carries the full masks in its `used` / `forbid` state.

The engines omit other hidden full-tree decoration. That omission enlarges
the frontier; it cannot make this mandatory boundary subset unsafe.
