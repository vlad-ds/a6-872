# PRUNE CERTIFICATE — P3-L3-GENERATOR-FROZEN-STATE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity

- Source: `pro/r0r1/superperm_certificate_pipeline/general_kernel_generator.py`
- Function: `enumerate_kernels`
- State schema: `_State(root,loop_mask,class_mask,edge_mask,beta,delta)`,
  lines 105–112
- Dedup sites: `levels`/`next_levels`, lines 219–221 and 271–283

## Exact predicate, carrier, and order

At one fixed root and loop-count depth, insertion into `set[_State]` discards
only an exactly equal six-field state. The survivor is a final-kept same-site
carrier. There is no preference or score tie: equal values are
indistinguishable. Incoming expansion and Python set iteration order can
change discovery order, but not the mathematical frontier.

Downstream reads are precisely the six state fields: loop eligibility uses
`loop_mask`; attachment and beta use `class_mask`; final requirements and
record construction use `edge_mask`; resource and acceptance tests use
`beta,delta`; root-order checks use `root`.

## Four program-point obligations

1. **Initialization:** every admissible root subset creates its complete
   six-field state before deduplication.
2. **Expansion closure:** equal states, under the immutable `GeneratorSpec`,
   have identical legal loop/subset choices and identical successors.
3. **Prune preservation:** the discarded history is dominated by the retained
   equal state, so its continuation language is equal.
4. **Acceptance:** all terminal checks and the emitted `KernelRecord` are pure
   functions of the retained fields.

## Composition and evidence

This composes with later `final_seen` dedup because both equivalences preserve
the exact selected-edge language. The conformance receipt independently
compared exact edge-mask sets on bounded 10-, 12-, and 8-loop universes:
10,219,660 assignments, 423 strata, zero symmetric differences, and a
negative control missing 3,456 kernels. It hashes this exact source at
`95af13d90374c627e5b78ae1beca44ee010847baeb21f03656bc85d6fc39164b`.
That receipt is bounded evidence; the universal equality proof above is the
certificate.

