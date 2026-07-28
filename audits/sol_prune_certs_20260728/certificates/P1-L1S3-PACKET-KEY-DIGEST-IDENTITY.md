# PRUNE CERTIFICATE — P1-L1S3-PACKET-KEY-DIGEST-IDENTITY

**Verdict:** INSUFFICIENT  
**Category:** SUB  
**Owner/scope:** `cellclass:d4-l1s3j3-delta2`, beta-zero rigid-overlay
packet-key family

## Identity, exact source, and production order

Immutable release:
`incoming/releases/delta2_l1_exact_boundary_portable_release.zip`, SHA-256
`d37d91016ba1e56345575517b0ba365c7108a680fbb259f1cc5d2c3779c84150`.

Archive member `source/scan_packet_keys_chunk.py`:

- lines 9–18 form the full ordered packet-owner key: twenty good components
  are ordered by their exact loop tuples, every canonical packet contributes
  its ordered four-owner row, and all 180 rows form one tuple;
- lines 25–32 enumerate a cover's forty selected-incidence overlays and retain
  the rigid `beta=0,h=2,g=20` stratum;
- line 33 serializes the full tuple with `repr`, computes only
  `sha256(raw).hexdigest()`, and thereafter names the carrier by that digest;
- line 34 increments `keys[digest]` and stores only the first example at the
  digest;
- lines 38–39 serialize digest counts and one example per digest. The full key
  is not serialized.

Archive member `source/merge_packetkeys.py`, lines 7–13, merges counters and
examples by digest alone. It never reconstructs or compares the full ordered
key. `source/solve_packet_keys_exact.py`, lines 7–20, then iterates that merged
digest table, so packet-column solving and every later beta-zero A/B/C port
search are downstream of this site.

The source iteration order is cover order, lexicographic `combinations` order,
lexicographic two-bit order, then input chunk order. `setdefault` makes the
first row at a digest the kept representative. This deterministic order does
not establish equality of full keys.

## Full incoming carrier and downstream reads

The exact incoming carrier at the site is:

```text
(
  cover: sorted 25-loop tuple,
  keep: sorted 3-subset of the five excess classes,
  cut: complementary ordered 2-subset,
  bits: ordered two owner choices,
  components: exact incidence components with
      (loops, classes, selected incidence edges, beta, deficiency),
  packet_key: ordered tuple[180] of ordered tuple[4] owner IDs in {-1,0..19}
)
```

The stored carrier is only:

```text
(sha256(repr(packet_key)), multiplicity, first_example_overlay)
```

Downstream reads more than multiplicity: it reconstructs the first example's
components and packet columns, asks whether A/B/C ownership constraints have
a realization, expands surviving physical packet solutions, builds component
ports and phase modules, and searches exact seams. Two unequal full keys at
one digest can have different column sets, physical-port languages, and final
acceptance languages.

## Corrected-schema obligations

1. **Initialization — satisfied before this site.** The entered-cover
   generator and the forty-overlay loop expose the intended rigid-overlay
   inputs to `packet_key`.
2. **Expansion closure — satisfied before this site.** The full ordered
   packet-owner tuple contains every field needed to derive packet columns.
3. **Prune preservation — not proved under exact semantics.** A non-first
   carrier at digest `d` is dropped. The final-kept carrier at `d` is a valid
   same-site dominator only if the two full packet keys are equal. The
   implementation retains neither key and performs no equality comparison.
   SHA-256 equality is not a mathematical proof of full-key equality, so the
   required PM implication cannot be established.
4. **Acceptance — not established.** Later search is run only for the first
   example. Without full-key equality, its acceptance language need not equal
   the union of all carriers merged at the digest.

This is not a discovered SHA-256 collision or a demonstrated cell
counterexample. It is an exact-certificate gap: the finite observed digest
set and byte-identical replay do not prove collision freedom over the
mathematical carrier universe independently of the generator under test.

## Fail-stop boundary and repair

This family is fail-stopped at line 33. No positive certificate is issued for
`merge_packetkeys.py`, `solve_packet_keys_exact.py`, the A/B/C packet-column
filters, survivor multiplicity aggregation, beta-zero orbit quotient, or the
downstream A/C physical-port searches in this digest-only chain.

Preferred repair: retain a canonical byte encoding of every full packet key
and compare bytes/full tuples inside each digest bucket before merging; key
the exact table by the full value. Then regenerate all chunks, bind exact
shard intervals, merge with duplicate/full-key assertions, and replay every
downstream branch. A weaker alternative is an explicit ledger row declaring
a computational collision-resistance assumption, if campaign policy permits
such assumptions. Until one repair is registered, keep the owner open/capped.
