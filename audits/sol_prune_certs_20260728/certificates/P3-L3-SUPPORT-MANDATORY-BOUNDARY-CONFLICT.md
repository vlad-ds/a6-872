# PRUNE CERTIFICATE — P3-L3-SUPPORT-MANDATORY-BOUNDARY-CONFLICT

**Verdict:** CERTIFIED  
**Category:** DIRECT / INV  
**Scope:** `cellclass:d4-l3-support`, s10/s11 d0 and applicable d1 branches

## Identity

- Source:
  `pro/r0r1/superperm_certificate_pipeline/l3_s11_s10_support_certificate.py`
- Residual disjointness: lines 128–148
- Mandatory-support filter: lines 150–165

Carrier schema is `(tag,layout,r0,r1,r2)`, where each chain record retains
complete `union`, `loopset`, start/exit, and chain identity.
`mandatory_boundary_support(tag,d)` returns exact boundary loop IDs and
mandatory selected-class masks. The filter rejects any clean class or loop
conflict with them.
That zero-conflict test is the exact predicate.

At d0 both boundary loops are full. At d1 the specified root boundary loop
omits exactly the terminal-gap class and every other incidence is mandatory.
Distinct incidence components cannot share class or loop vertices. No tie or
ordering quotient is used.

## Four obligations

1. **Initialization:** every exact abstract port configuration, layout, and
   complete chain tuple is enumerated.
2. **Expansion closure:** all pairwise-disjoint clean tuples reach the support
   filter.
3. **Prune preservation:** a mandatory class/loop conflict has no anomalous
   component completion.
4. **Acceptance:** only zero-conflict residuals could proceed; the recorded
   applicable censuses have none.

The source asserts exact expected finite counts for every `(s,d)` branch.
These are deterministic provenance/regression checks, not an independent
implementation receipt; the certificate is the mandatory-incidence proof.
