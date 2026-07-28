# PRUNE CERTIFICATE — P1-L1S2-CHOICE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, owner beta-one DP

## Site and equality

`solb/l1_euler_dp_certificate_j3_cpp.cpp`, lines 196–223. Choosing one edge
of an option as the current edge creates:

```text
Choice(component, extra, target, residual_count, residual[3])
```

Residual entries inherit the option's sorted edge order. Each source-port row
is sorted by the full five-field `Choice::operator<` at lines 56–68, then
exact duplicates are erased. No first-by-hash replacement occurs.

## Carrier and downstream reads

The incoming carrier is `(source_port,component,extra,chosen target,all other
port edges)`. Downstream reads every stored field to clear the component bit,
decrement remaining extra, update current port, and append the residual edge
multiset. Unused residual slots are zero.

## Four obligations

1. Initialization: every distinguished edge of every canonical option makes
   one choice.
2. Expansion: all downstream fields are present.
3. Prune: a removed choice is full-field equal to the final-kept choice in
   the same source row.
4. Acceptance: equal choices produce equal normalized successor states for
   every compatible incoming state.

Iteration order changes neither the set nor its downstream language.
