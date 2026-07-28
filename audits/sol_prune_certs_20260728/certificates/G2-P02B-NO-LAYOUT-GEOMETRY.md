# PRUNE CERTIFICATE — G2-P02B-NO-LAYOUT-GEOMETRY

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** the S7 and S8 two-colour and one-colour geometry enumerators

## Exact frozen program points

| Cell | Bound archive (SHA-256) | Exact member (SHA-256) | Function and prune lines |
|---|---|---|---|
| S7 | `incoming/releases/s7_j2_x0_release.zip` (`2a13c2a969474fb80b90ac6eeae0427280b7385eb587378401abeb6f9da4a488`) | `s7_j2_x0_release/s7_j2_geometry.py` (`0be0d27f93659825c6113fa80c3f6c6d2234e67e07844e09dc87d120505c997a`) | `viable`, 36–45, predicate 43–44; `viable_one`, 59–67, predicate 65–66 |
| S8 | `incoming/releases/s8_j2_x0_release.zip` (`acd664129971762c094c6ad56edbe99ff249f90dc0aa1747b57bcf375245a07b`) | `s8_j2_x0_release/s8_j2_geometry.py` (`0be0d27f93659825c6113fa80c3f6c6d2234e67e07844e09dc87d120505c997a`) | `viable`, 36–45, predicate 43–44; `viable_one`, 59–67, predicate 65–66 |

The two member files are byte-identical, but both frozen implementations are
bound explicitly; no wildcard or “corresponding copy” identity remains.

## Full incoming carrier and every downstream read

For `viable`, the full carrier at the prune is
`(dH,dK,Dtot,N,Dc,pat,counts,tokens,modes,ls)`: both anomaly deficiencies,
total deficiency and component count, the ordered four-symbol word, all five
positional presence bits, the complete token sequence, every endpoint mode,
and the full exact layout tuple. S7
`build_s7_all_data.py:11–45` and S8 `make_clean_catalog.py:7–41` read every
one of `pat`, `counts`, `tokens`, `modes`, and every entry of `ls`; the
deficiencies are read from the owning call/loop and serialized with each
case. The release verifiers additionally read `len(ls)` for exact censuses.

For `viable_one`, replace `(dH,dK,pat)` with `(d,HHH)` and use four ordered
presence bits. Its in-archive downstream is the `__main__` census at lines
69–74 and the release verifier, which read every emitted layout through
`len(x[-1])`; no hidden field of an omitted row is consumed.

## Exact predicate, order, and ties

`layouts(modes,Dc,N)` is computed first. The program appends the complete row
iff `bool(ls)`; therefore the exact drop predicate is `ls == ()`. Pattern
order is the frozen tuple order, presence vectors follow
`product((0,1),repeat=5 or 4)`, and the layout recursion visits increasing
`b`, then increasing `L`. There is no score, preference, or tie survivor.

## Four obligations and composition

1. **Initialization:** the functions visit every declared pattern and every
   positional presence vector with the exact residual totals.
2. **Expansion closure:** `layouts`, certified separately by G2-P02A, tries
   every admissible exact category at every present slot.
3. **Prune preservation:** `ls==()` means the fiber over this exact geometry
   contains no completion, so its downstream language is empty.
4. **Acceptance:** downstream search is the union over individual layouts;
   all nonempty fibers are emitted with every field downstream reads.

This site follows the exact residual recurrence and precedes catalogue
interning/serialization. Omitting an empty fiber cannot interact with later
deduplication or symmetry quotients. No finite universe produced by the code
under test is used in this direct proof.
