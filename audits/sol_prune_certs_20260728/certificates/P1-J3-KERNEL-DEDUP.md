# PRUNE CERTIFICATE — P1-J3-KERNEL-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, all one-/two-loop component
kernel strata used by the release

## Identity and predicate

Source:
`s1_j3_x0_complete_release/src/build_component_kernel.cpp`, `Rec::operator<`
line 2 and `build` lines 6–7. Records are inserted into one final
`set<Rec>`. Equality is exact equality of

```text
(ordered path-port vector p, c0, c1, l0, l1, l2).
```

The final-kept record is the one set element at the same output site. Set
iteration is lexicographic; insertion order does not choose an extremal
member.

## Full state and downstream reads

Pre-dedup raw state additionally contains loop IDs, selected incidence edges,
transition submask, and path-cover construction history. The emitted
`Ker{ordered p,Mask{c0,c1,l0,l1,l2}}` is the full downstream schema.
Consumers read exact file stratum `(nloops,kpaths,d)`, all ordered endpoints,
and all five masks for transport, W3 seams, support disjointness, caching, and
terminal coverage. They do not read construction history.

## SUB claim and four obligations

For equal keys `a,b`, every downstream predicate and transition receives
identical values; therefore
`Cont#(a)=Cont#(b)`. The dominator is final-kept, same-site, and not later
removed by another antichain pass.

1. **Initialization:** every legal raw kernel is inserted.
2. **Expansion closure:** expansion from either duplicate is byte-for-byte
   the same expansion from the kept key.
3. **Prune preservation:** each dropped duplicate has the final set element
   as an equal-language carrier.
4. **Acceptance:** terminal predicates read only fields in the key.

Normalization precedes this site and transports every key field. Later caches
also use the complete dynamic join inputs. No later predicate can distinguish
the dropped construction history.

## Conclusion

This is exact full-signature dedup, not projected-key compression. SUB is
certified without a finite sample.
