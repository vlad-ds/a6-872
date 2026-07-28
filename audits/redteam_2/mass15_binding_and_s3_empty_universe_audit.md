# Mass-15 binding and s3 empty-universe audit

Date: 2026-07-28

## Result

Two evidence hazards remain, although neither presently changes a proved
zero.

1. `table:mass15-covers` still authenticates the semantically wrong v1
   release.  The row's checker only runs the v1 `CHECKSUMS.sha256`, and its
   note still says that the v1 verifier reconstructs the physical
   120-coordinate incidence vector.  That physical-semantics claim is false:
   the v1 generator/verifier share a loop-order interpretation error.  A
   current consumer must pin the repaired v2 database and its final receipt,
   rather than cite this ledger row or the v1 database hash alone.
2. `solb/certify_solb11_s3_r4_d4_kernel_join.py` would turn an empty target
   kernel enumeration into an UNSAT receipt.  `exact_search` returns
   `witness=None` after any exhausted iterator, including an iterator that
   yielded zero kernels (lines 461-466), and `build_receipt` defines
   `complete = result.witness is None` (line 513).  Its exact positive census
   assertion is only for the different calibration sector r2,d0 (lines
   469-500).  There is no required positive target r4,d4 kernel/cover count
   or nonempty digest check before the UNSAT verdict.

The second condition is not a current false zero: a live probe of the first
five target kernels found five valid `(r,d,beta)=(4,4,0)` kernels, each with
15-43 two-path covers.  It is nevertheless the same empty-universe failure
mode as the earlier s4 loader and should be fail-closed before this checker
is used as closure evidence.

The new split-sector DRAT finalizer does not use either mass-15 database.
The initial raw-formula LRAT diagnostic failed on duplicate-literal handling,
but that failure was subsequently isolated: two independent clause-stream
audits reproduced removal of 5,400 duplicate literal occurrences and 15,120
tautological clauses exactly, and fresh streamed DRAT-to-LRAT replay of the
equivalent normalized formula returned `s VERIFIED` and `c VERIFIED`.  This
signs only the exact `root16/profile-e3/r4-d4` Hall shard.  No finalized
receipt exists, and the prospective scope explicitly excludes the whole
sector, beta-zero branch, and cell, so this result neither uses nor repairs
the defective kernel-join checker.

## Exact bindings

Wrong-semantics v1:

* `pro/mass15cover/mass15_cover_db_release/mass15_cover_db.bin`
  `e0bdcdd3e55bbe62d79e45365168d893f425ca5ace4d8b7a1e73cfe4b75f9f61`
* `pro/mass15cover/mass15_cover_db_release/verify_mass15_cover_db.cpp`
  `55f7ce9966aa8e6768f2dc883e0a9a5aec587b46eb4ad9fa31bbae9f77df71c3`
* `pro/mass15cover/mass15_cover_db_release/verify_result.json`
  `ae025e092f4a75a4e032aee45a120d775b4627433d2ca1ed1d79f34d7ac64714`

Repaired physical v2:

* `runs/solb_7/mass15_cover_db_v2/mass15_cover_db_v2.bin`
  `17e63fc2f7f456beadbe1c7cae3a71e7e55140bf2f77305d578451b7bded9101`
* `runs/solb_7/mass15_cover_db_v2/final_receipt_f6af34fc42e151890426df4682c5776970e41015714ba033c4f85a755f0f6c18.json`
  `f6af34fc42e151890426df4682c5776970e41015714ba033c4f85a755f0f6c18`
* `runs/solb_7/mass15_cover_db_v2/final_receipt.json`
  `36884c471b9b0bad53d90eb6aa8893fcecc20982d6ed8ec2968048f6dab7342c`
* `runs/solb_7/mass15_cover_db_v2/verify_result.json`
  `1297bd5fe4c7d823ac67330d459823ca44910c3265fd2cee84aa443c30715784`
* `runs/solb_7/mass15_cover_db_v2/loop_remap_old_db_to_physical.txt`
  `ccbd85d0f9bfdf1d740ebd45f9111685399515242c232662b5e2f0a7ae7e0f48`

The v2 final receipt records 6,408,453 covers over 1,860 orbits, a bijective
144-loop remap (66 fixed, 78 moved), and a full independent physical replay.
Its explicit boundary is important: it verifies the repaired records, while
exhaustiveness of the frozen Gamma enumeration remains inherited from the
separate census.

## Minimal reproductions

Hashes:

```sh
shasum -a 256 \
  pro/mass15cover/mass15_cover_db_release/mass15_cover_db.bin \
  pro/mass15cover/mass15_cover_db_release/verify_mass15_cover_db.cpp \
  pro/mass15cover/mass15_cover_db_release/verify_result.json \
  runs/solb_7/mass15_cover_db_v2/mass15_cover_db_v2.bin \
  runs/solb_7/mass15_cover_db_v2/final_receipt.json \
  runs/solb_7/mass15_cover_db_v2/final_receipt_f6af34fc42e151890426df4682c5776970e41015714ba033c4f85a755f0f6c18.json \
  runs/solb_7/mass15_cover_db_v2/verify_result.json \
  runs/solb_7/mass15_cover_db_v2/loop_remap_old_db_to_physical.txt
```

Empty target iterator:

```sh
.venv/bin/python -c 'from solb import certify_solb11_s3_r4_d4_kernel_join as c; c.normalized_kernels=lambda: iter(()); r=c.exact_search(c.exact_layouts(),progress_every=0); print({"counts":dict(r.counts),"witness":r.witness,"kernel_sha256":r.kernel_sha256,"would_be_complete":r.witness is None})'
```

Observed output:

```text
{'counts': {}, 'witness': None, 'kernel_sha256': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', 'would_be_complete': True}
```

Live nonempty target probe:

```sh
.venv/bin/python -c 'from itertools import islice; from solb import certify_solb11_s3_r4_d4_kernel_join as c; ks=list(islice(c.normalized_kernels(),5)); print(len(ks)); print([(k.loop_count,k.beta,k.delta,k.edge_count,k.class_mask.bit_count(),len(c.metric.k_path_covers(k.selected_pairs(),2))) for k in ks])'
```

Observed output:

```text
5
[(4, 0, 4, 16, 13, 25), (4, 0, 4, 16, 13, 15), (4, 0, 4, 16, 13, 15), (4, 0, 4, 16, 13, 15), (4, 0, 4, 16, 13, 43)]
```
