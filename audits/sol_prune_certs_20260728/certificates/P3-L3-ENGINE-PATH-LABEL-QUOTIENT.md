# PRUNE CERTIFICATE — P3-L3-ENGINE-PATH-LABEL-QUOTIENT

**Verdict:** CERTIFIED  
**Category:** O7 / DIRECT  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity and predicate

- Source: `solb/solb5_l3_residual_engine.py`
- Sites: sorted start pair, 875–877; lookup, 904–910; association restoration,
  911–915; port filter, 916–926

The metric cover is an unordered pair of full path records. The engine sorts
the candidate’s two starts, looks up that canonical pair, then restores the
candidate-specific first/second exit association before reading
`middle_start` and `terminal_start`. It accepts only exact weight `(3,3)`.

## Schema and obligations

Each cover summary retains both starts, both exits in start-sorted order, and
multiplicity. Candidate schema retains both labeled starts and downstream
ports.

1. **Initialization:** metric enumeration emits every unordered two-path
   cover.
2. **Expansion closure:** sorting only changes the order of the two path
   records.
3. **Prune preservation:** the inverse comparison at 911–915 recovers the
   original label association exactly.
4. **Acceptance:** both labeled exit-to-port weights are tested after recovery.

This is an O7 path-label quotient, not a symbol-label O6 quotient. Start or
cover discovery order cannot change the canonical key. No site-specific
independent receipt exists; the mapping is an explicit two-element bijection.

