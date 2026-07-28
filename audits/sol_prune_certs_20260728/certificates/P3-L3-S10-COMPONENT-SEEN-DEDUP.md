# PRUNE CERTIFICATE — P3-L3-S10-COMPONENT-SEEN-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Identity

- Source/function:
  `pro/r0r1/superperm_certificate_pipeline/s10_exact_kernel_search.py::
  candidate_search`
- Lines: 43 and 51–55
- Key: `(loop_mask,D,omitted_class)`

The exact predicate is key equality; that key is the same-site carrier schema.

The candidate-local clean masks, full-loop universe, required starts, and
ports are constant. The key uniquely determines the deficient support, every
full support, exact edge set `E`, and class mask. `tree_states` may reach it by
several insertion orders; the first representative is fully processed before
later equal representatives are skipped.

## Four obligations

1. **Initialization:** all deficient-loop/omission roots are generated.
2. **Expansion closure:** every first-seen key is passed to `build_E` and the
   complete cover enumerator.
3. **Prune preservation:** a later equal key has exactly the already-processed
   edge and continuation language.
4. **Acceptance:** starts and port weights depend on candidate constants and
   the equal edge set only.

There is no lossy tie. Discovery order selects which identical history is
processed, not whether the component is processed. The 1,279,816 component
census is execution evidence; no independent implementation receipt exists.
