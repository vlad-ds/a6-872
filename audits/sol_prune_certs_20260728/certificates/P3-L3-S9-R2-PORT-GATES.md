# PRUNE CERTIFICATE — P3-L3-S9-R2-PORT-GATES

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** `cellclass:d4-l3-s9`

## Identity and predicate

- Source/function: `solb/solb4_l3_s9_engine.py::exact_r2`
- Lines: 747–751, 811–849

The carrier schema is the complete Candidate plus one full metric cover.

Each metric path record retains start, exit, and full ordered edge path.
Candidate retains root start, `a2`, middle start, optional terminal start, and
all clean masks. The code rejects equal two-path starts, covers missing either
required start, first port weight not three, and—when a terminal clean chain
exists—second port weight not three.

Two disjoint nonempty paths cannot share their first selected generator.
Dictionary lookup by full start permutation is exact. `terminal_start=None`
means there is no second clean-chain interface, so no second weight is
required.

## Four obligations

1. **Initialization:** every exact full-tree metric cover is iterated.
2. **Expansion closure:** all distinct required-start covers proceed to port
   evaluation.
3. **Prune preservation:** every rejection contradicts a literal port or
   disjoint-path requirement.
4. **Acceptance:** survivors retain identity, loop mask, both exits, both
   weights, and every path edge.

Cover iteration order cannot change acceptance and survivors are uncapped.
The recorded zero census is production evidence; no separate port-gate
conformance receipt is claimed.
