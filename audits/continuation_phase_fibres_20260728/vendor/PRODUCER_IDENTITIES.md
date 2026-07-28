# Producer identities and commands

All commands are relative to this release root. `CHECKSUMS.sha256` is the
source and input identity: it binds every named file byte-for-byte. C++ builds
use only C++17 standard headers through `src/portable_std.hpp`.

## Recut reverse producer and consumer

These commands were run for this recut and have durable receipts:

```bash
clang++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc \
  src/reverse_10_hkkh_emit.cpp -o bin/reverse_10_hkkh_emit

./bin/reverse_10_hkkh_emit \
  ./inputs/s3_all_fd_enriched_records.bin \
  ./inputs/s3_all_fd_cases.txt ./inputs/loop_data.bin \
  2025 2068 ./shards/reverse_nonempty/revpart_2025_2068.bin

clang++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc \
  src/axis_empty_r1_emit.cpp -o bin/axis_empty_r1_emit

./bin/axis_empty_r1_emit \
  ./inputs/s3_all_fd_enriched_records.bin \
  ./inputs/s3_all_fd_cases.txt ./inputs/loop_data.bin \
  1 0 HKKH 0 430 \
  ./shards/reverse_empty/reverse_10_hkkh_empty_0000_0430.bin

./bin/axis_empty_r1_emit \
  ./inputs/s3_all_fd_enriched_records.bin \
  ./inputs/s3_all_fd_cases.txt ./inputs/loop_data.bin \
  1 0 HKKH 430 860 \
  ./shards/reverse_empty/reverse_10_hkkh_empty_0430_0860.bin

./bin/axis_empty_r1_emit \
  ./inputs/s3_all_fd_enriched_records.bin \
  ./inputs/s3_all_fd_cases.txt ./inputs/loop_data.bin \
  1 0 HKKH 860 1290 \
  ./shards/reverse_empty/reverse_10_hkkh_empty_0860_1290.bin

python3 src/rebuild_derived.py --check

clang++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc \
  src/forest_total1_rev.cpp -o bin/forest_total1_rev

./bin/forest_total1_rev 0 610230 \
  ./states/rich_s3_10_hkkh_complete.bin

./bin/forest_total1_rev 0 3280 \
  ./deltas/frozen_only_vs_fresh_complete.bin
```

The other 210 nonempty segments were completed in the earlier uniform fresh
invocation. Every exact range command is recorded per row in
`receipts/rev_segment_manifest_fixed.json`. The one segment that invocation
had reused without a run log, `[2025,2068)`, is the portable recut rerun shown
above and is byte-identical to the pre-existing file.

The observed prior-invocation identity is:

```bash
clang++ -O3 -DNDEBUG -std=c++17 -I replay_1/compat \
  replay_2/s3/reverse_10_hkkh_emit.cpp \
  -o task1_producer_replay_20260728/bin/reverse_10_hkkh_emit

python3 task1_producer_replay_20260728/run_211_shards.py \
  --binary task1_producer_replay_20260728/bin/reverse_10_hkkh_emit \
  --records task1_producer_replay_20260728/generated_catalogues/s3_all_fd_enriched_records.bin \
  --cases task1_producer_replay_20260728/generated_catalogues/s3_all_fd_cases.txt \
  --loops task1_producer_replay_20260728/generated_catalogues/loop_data.bin \
  --shard-dir task1_producer_replay_20260728/shards \
  --log-dir task1_producer_replay_20260728/logs \
  --receipt task1_producer_replay_20260728/producer_211_receipt.json \
  --jobs 5
```

Its observed source SHA-256 is
`245097f639a4452f4d139217cf6c2e223d74dbcb456f5511a2797e892cee1d9c`
and binary SHA-256 is
`d121350c2ec3b2489b21dee77d872b5e4dc6fd526ab70511d210a4e618e8b9ea`.
The packaged portable source keeps the same algorithm body but replaces the
nonstandard umbrella include with `src/portable_std.hpp`; it is not claimed
to be byte-identical source.

## Six load-bearing branch producer families

The table lists the retained source identity and portable build command for
every heterogeneous producer family. Results and freshness status are in
`BRANCH_INVENTORY.json`.

| Branch | Producer source | Portable build command | Result identity |
|---|---|---|---|
| beta=1 full | `src/beta1_full_relax.cpp` | `c++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc src/beta1_full_relax.cpp -o beta1_full_relax` | `receipts/beta1full.out` |
| beta=1 deficiency one | `src/beta1_d1_relax.cpp`, `src/beta1_d1_collect.cpp`, `src/exact_beta1_d1.py` | `c++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc src/beta1_d1_relax.cpp -o beta1_d1_relax` and the analogous command for `beta1_d1_collect.cpp` | `receipts/exact_beta1_d1.out` |
| one component, three blocks, full | `src/one_colour_full_fast.cpp` | `c++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc src/one_colour_full_fast.cpp -o one_colour_full_fast` | `receipts/onefullfast.out` |
| one component, three blocks, deficiency one | `src/collect_one_d1_states.cpp`, `src/exact_one_d1_threeblock.py` | `c++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc src/collect_one_d1_states.cpp -o collect_one_d1_states` | `receipts/exact_one_d1_threeblock.out` |
| one component, three blocks, deficiency three | `src/one_colour_d3_r1.cpp` | `c++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc src/one_colour_d3_r1.cpp -o one_colour_d3_r1` | `fresh_evidence/one_colour_d3_replay.log` |
| two components, full/full | `src/fullfull_exact_candidates.cpp`, `src/fullfull_all_domain_exact.cpp` | `c++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc src/fullfull_all_domain_exact.cpp -o fullfull_all_domain_exact` | `fresh_evidence/fullfull_replay.log` and `receipts/ffexact.out` |
| full/deficient, d=1 | `src/s3_fd_d1_exactH_collect.cpp`, `src/exact_forest_generic.cpp` | standard command above, replacing the source and output names | `fresh_evidence/replay_exactH_merged.bin`, `receipts/forest_exactH.out` |
| full/deficient, d=2..5 | `src/s3_all_fd_transferfree.cpp` | `c++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc src/s3_all_fd_transferfree.cpp -o s3_all_fd_transferfree` | `receipts/alltf_d2.out` through `receipts/alltf_d5.out` |
| deficient/full, d=1 | `src/reverse_10_hkkh_emit.cpp`, `src/axis_empty_r1_emit.cpp`, `src/forest_total1_rev.cpp` | exact recut commands above | `receipts/reverse_forest_recut.json` |
| deficient/full, d=2..5 | `src/s3_all_def_full_hkkh_range.cpp` | `c++ -std=c++17 -O2 -Wall -Wextra -pedantic -Isrc src/s3_all_def_full_hkkh_range.cpp -o s3_all_def_full_hkkh_range` | `receipts/alldf_d2_combined.json`, `receipts/alldf_d3.out` through `receipts/alldf_d5.out` |
| shared deficiency | `src/collect_rich_s3_fast.cpp`, `src/collect_empty_s3.cpp`, `src/exact_forest_s3_11.cpp`, `src/exact_forest_generic.cpp` | standard command above, replacing the source and output names | `receipts/forest11_complete.out`, `receipts/forest12.out`, `receipts/forest21.out` |

## Historical limitation

For retained archive computations, the archive preserved sources, final
states, and deterministic result ledgers, but not every producer binary,
compiler identity, generated intermediate, or original command transcript.
This file provides exact portable rebuild commands and source identities; it
does not mislabel those retained computations as fresh. The recut reverse
branch is the exception: its exact source, binaries, inputs, segment files,
commands, and zero receipt are all present.
