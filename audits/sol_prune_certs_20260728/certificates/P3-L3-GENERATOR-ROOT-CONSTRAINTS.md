# PRUNE CERTIFICATE — P3-L3-GENERATOR-ROOT-CONSTRAINTS

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** l3 s5–s8 general generator

## Identity and predicate

- Source/functions: `general_kernel_generator.py::_candidate_roots`, lines
  157–161; `_root_subsets`, lines 164–175; caller gate, 205–207
- Carrier: proposed root plus complete root subset
  `(class_mask,edge_mask,deficiency)` and immutable `GeneratorSpec`
- Predicate: root must be fixed/allowed and not forbidden; root subset must
  avoid forbidden classes and contain every required root incidence

Downstream reads root and all three subset fields. No score or tie is used.

## Obligations, composition, evidence

1. **Initialization:** every allowed root and every admissible nonempty root
   subset is examined.
2. **Expansion closure:** every retained root subset becomes a complete
   `_State`.
3. **Prune preservation:** each rejection contradicts a literal cell
   requirement and has empty completion language.
4. **Acceptance:** forbidden and required masks are also checked in emitted
   records.

Order of roots/subsets is immaterial. This composes with fixed-root
noncanonical s5–s8 calls. The bounded independent receipt exercised fixed
root, required incidence, forbidden class, and forbidden loop settings with
zero differences.

