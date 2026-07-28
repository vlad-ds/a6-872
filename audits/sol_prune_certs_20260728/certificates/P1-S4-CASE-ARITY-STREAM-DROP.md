# PRUNE CERTIFICATE — P1-S4-CASE-ARITY-STREAM-DROP

**Verdict:** FAILED  
**Severity:** malformed input silently becomes an under-generating/undefined search  
**Category:** DIRECT (loader/early-stream failure)  
**Family status:** S4 one-colour/full family STOPPED at this site

## Identity and scope

Frozen archive:
`incoming/releases/s4_j2_x0_release.zip`

Archive SHA-256:
`93a7e8e14ca36bcda643931a9971893d58ee06846e9b8dd055dc8431217d7a6d`

- Producer:
  `s4_j2_x0_release/src/build_s4_one_data.py`, lines 19–25
- Consumer:
  `s4_j2_x0_release/src/one_colour_full_s5.cpp`, `load`, line 6
- Downstream search: the same C++ file, `main`, line 10
- Alias/install order:
  `s4_j2_x0_release/run_all.py`, lines 31–43 and 54–55
- Owner: `cellclass:d4-l2j2-column`
- Exact cell: `(e,l,s,j,x,beta)=(2,2,4,2,0,0)` with `Delta=6`
- Branch: one full anomalous component repeated in three blocks

## Incoming semantic schema

The mathematical record is a four-slot chronological clean layout. Each slot
is optional and must retain its position.

```text
four ordered optional category IDs
binary Rec { start:uint16, exit:uint16, Mask{c0,c1,l0,l1,l2} }
category header {B,L,mode,n}
text CASE row
```

The producer emits only present regions:

```python
tuple(kid[x] for x in zip(lay, modes))
```

Thus a one-empty layout has three integers rather than four.

## Exact implementation behavior

The consumer always performs:

```cpp
array<int,4> x;
t >> tag >> x[0] >> x[1] >> x[2] >> x[3];
CS.push_back(x);
```

It does not check stream state or row arity. The first shipped short row causes
the fourth extraction to consume the next `CASE` token and set `failbit`; the
array is still pushed, and every later extraction fails while all 260 arrays
are still pushed.

Downstream code unconditionally reads all four category IDs, constructs
pre/between/post option vectors, sorts them by size, performs mask/system DFS,
and returns early on the first complete quad.

## Required carrier claim

Prune preservation would require the serialized stream to retain every one of
the four chronological positions or prove all layouts with an empty position
dead before serialization. It does neither.

The required incoming invariant “every CASE row has arity four” is false:
256 rows have four IDs and four rows have three IDs, one for each possible
empty slot.

## Independent finite evidence

The positional review independently regenerated:

- 39 categories;
- 260 cases;
- 256 all-nonempty cases;
- four one-empty cases;
- positional table SHA-256
  `89e857846377007464f10156f512387655c09851ac9ecfa9c33bbb9671a7ee99`.

Its loader preserves empty slots with `-1`. The corrected eight-range cover of
`[0,720)` checks:

```text
configurations  134,222,920
port systems      9,292,356
partial pairs       438,564
complete quads             0
```

The old parser reproducer records zero successful case extractions and 260
unconditional pushes. Evidence:

- `replay_1/evidence/column_walk/S4_POSITIONAL_REVIEW.md`;
- `replay_1/RANGE_SHARD_AUDIT.md`, S4 loader section;
- `replay_1/evidence/range_shards/s4_case_loader_reproducer.json`.

## Four program-point obligations

1. **Initialization:** **fails.** Four valid positional layouts are serialized
   with a shape the consumer cannot read.
2. **Expansion closure:** **fails.** After the first short row, the stream is
   failed and the intended remaining cases do not become their declared
   search states.
3. **Prune preservation:** **fails.** No final-kept same-site carrier or
   pre-search dead-state proof replaces the lost positional layouts.
4. **Acceptance:** the corrected positional replay establishes the branch
   zero, but the frozen consumer's `ZERO cases 260` text proves only 260
   pushes, not 260 parsed cases.

## Composition and iteration order

The producer loops in deterministic case order. The consumer fails at the
first short row; its later option-size ordering and DFS cannot repair the
corrupted category vectors. The shipped verifier checks aggregate frozen
strings and does not validate row syntax or successful extraction.

## Conclusion

The frozen S4 one-colour/full implementation cannot be certified. The
mathematical zero is supported only by the superseding four-slot positional
replay. No evidence-tier consequence should credit the frozen parser.
