# PRUNE CERTIFICATE — G2-P07-COLOR-QUOTIENT

**Verdict:** CERTIFIED  
**Category:** DIRECT (O7 symmetry quotient)  
**Scope:** S7 and S8 two-colour geometry enumeration

## Exact frozen program points

| Cell | Bound archive (SHA-256) | Exact production member (SHA-256) | Function and lines |
|---|---|---|---|
| S7 | `incoming/releases/s7_j2_x0_release.zip` (`2a13c2a969474fb80b90ac6eeae0427280b7385eb587378401abeb6f9da4a488`) | `s7_j2_x0_release/s7_j2_geometry.py` (`0be0d27f93659825c6113fa80c3f6c6d2234e67e07844e09dc87d120505c997a`) | `patterns`, line 7; `viable`, lines 36–45, especially 39–44 |
| S8 | `incoming/releases/s8_j2_x0_release.zip` (`acd664129971762c094c6ad56edbe99ff249f90dc0aa1747b57bcf375245a07b`) | `s8_j2_x0_release/s8_j2_geometry.py` (`0be0d27f93659825c6113fa80c3f6c6d2234e67e07844e09dc87d120505c997a`) | `patterns`, line 7; `viable`, lines 36–45, especially 39–44 |

The exact in-archive evidence member for each cell is `verify_reversal.py`
(lines 45–66, SHA-256
`73e3eaa8404308d80b0e396240cdfbc54f97db9d0dd93fe5d2d0903db60225b9`).
The two archive/member pairs are named independently; no wildcard source
identity is used.

## Full incoming carrier and every downstream read

Before quotienting, the semantic carrier is
`(labelled_word,dH,dK,Dtot,N,counts,tokens,modes,layouts,full_colour_tag)`.
It includes the ordered four occurrences, both colour-attached deficiencies,
all five positional region bits, their token and endpoint-mode sequences, all
exact layouts, and the full/deficient colour tag used by the later branch
dispatch. Production retains the same carrier with `labelled_word[0]=='H'`.

S7 `build_s7_all_data.py:11–45` and S8
`make_clean_catalog.py:7–41` read the retained word, both deficiency values,
all presence bits/tokens/modes, and every layout entry; the word and
deficiencies are serialized into the C++ cases. Reversal dispatch reads the
word and full-colour tag. No downstream consumer reads the literal names H
and K except through these equivariant fields.

## Exact quotient, order, and tie rule

The unrestricted labelled set is the six 2+2 words. Colour exchange
`H <-> K` acts simultaneously on the word, `dH/dK`, endpoint-mode
deficiency lookup, and the full-colour tag. Production enumerates, in exact
tuple order, `HHKK`, `HKHK`, `HKKH`: the unique member of each orbit whose
first symbol is H. Because both colours occur, the first symbol gives a
unique normalization and there is no tie. Presence vectors and layouts then
use their frozen lexicographic/increasing-resource order; there is no score
or preferred witness.

## Four obligations and composition

1. **Initialization:** applying the first-symbol normalization to every one
   of the six labelled words yields exactly one of the three listed roots,
   with deficiencies and the full-colour tag renamed simultaneously.
2. **Expansion closure:** token construction, endpoint modes, exact layout
   recursion, class/loop constraints, and weights commute with global colour
   exchange.
3. **Prune preservation:** each omitted labelled word maps bijectively to its
   final-kept same-site representative; the complete downstream carrier is
   transported, not merely the word.
4. **Acceptance:** cell membership and the zero/nonzero witness predicate are
   invariant under colour renaming, so accepted completions occur in paired
   orbits.

The independent six-word orbit calculation is
`HHKK/KKHH`, `HKHK/KHKH`, and `HKKH/KHHK`. The in-archive reversal checker
also exercises the exact `normalize_word` transport, including the
full-colour tag. This certificate is O7 only and gives no O6 credit.
