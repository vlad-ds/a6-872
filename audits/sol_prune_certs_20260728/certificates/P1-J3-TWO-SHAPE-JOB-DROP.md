# PRUNE CERTIFICATE — P1-J3-TWO-SHAPE-JOB-DROP

**Verdict:** CERTIFIED  
**Category:** BND / INV  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, `T^3S^2` and `T^2S^3`
two-colour multiplicity forms

## Identity and exact behavior

Source:
`s1_j3_x0_complete_release/src/run_two_shapes.py`, lines 5–13, with terminal
check in `verify_release.py`, lines 77–99. Words are the sorted set of all
permutations, ten per shape. Jobs use the listed deficiency pairs only:

```text
T3S2: (0,0),(0,1),(0,2),(1,0),(1,1),(2,0),(3,0)
T2S3: (0,0),(0,1),(0,2),(1,0),(1,1),(2,0)
```

No tie exists. Thread-map preserves job-list order; a nonzero result stops
collection, and the verifier rejects a short zero result.

## Full state and downstream reads

Job state is
`(shape,dt,ds,Tpaths,Spaths,pattern,complete ordered Case rows)`. Case rows
contain `dt,ds,pattern,modes,cat[6]`, including `-1`. Kernel input is
`Ker{ordered path ports,all five masks}` in exact deficiency/path strata;
clean records contain category `B,L,mode`, endpoints, and all masks. Every
field is read by the consumer.

## Bound/invariant proof and obligations

Independent exact-layout DP finds nonzero rows for exactly the listed T3S2
pairs and for those T2S3 pairs plus `(0,3)`. The latter has a singleton of
deficiency three: it has `5-3=2` selected incidences and cannot occupy three
nonempty paths, so its component-kernel frontier is empty.

1. **Initialization:** every word in every feasible pair is a job.
2. **Expansion closure:** all case rows and kernels for each job are consumed.
3. **Prune preservation:** omitted pairs either have no exact layout or no
   required nonempty component path cover.
4. **Acceptance:** the verifier requires the exact 130-job set and all zero
   exits; early interruption cannot certify zero.

The strict bound is `selected_incidences < required_paths`; equality would be
kept by the kernel builder.

## Independent finite evidence

`check_s1_j3_prune_universes.py --check` uses the declarative category
specification and literal word sets, not case-producer output. It reproduces
all row counts and the strict `2<3` boundary. The site is certified.
