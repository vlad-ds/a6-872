# PRUNE CERTIFICATE — P1-L1S2-CHECKPOINT-SKIP

**Verdict:** CERTIFIED  
**Category:** SUB/DIRECT  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, replay resume path

## Exact sites, order, and composition

`solb/l1_euler_dp_certificate_j3_cpp.cpp`,
`certificate_j3::run`, lines 451–572:

- lines 459–472 regenerate the sorted fixed-Lambda quotient covers and the
  exact completion denominator;
- lines 474–488 scan the owner checkpoint JSONL in file order, extract
  `(cover_orbit,completion,s,j)`, ignore a line missing any one of those four
  integer fields, reject a parameter mismatch, reject a duplicate identity,
  and insert each valid identity into the exact `completed` set;
- lines 498–508 visit cover indices in ascending half-open range order and,
  inside each cover, completion indices in ascending half-open range order;
- lines 499–502 regenerate the complete ordered `values` vector before any
  skip;
- lines 509–511 perform the skip exactly when
  `completed.contains((cover,completion))`;
- otherwise lines 513–537 build the exact kernel/instance/proof and append
  the full owner record.

The persisted owner record is defined by `certificate_j3::write_record`,
lines 391–448. The wrapper
`replay_2/beta1_s2_j3/replay_beta1_s2_j3.py`, `records_complete`, lines
315–335, recognizes a complete role file only when it has exactly eight
records, the expected role schema, and the exact ordered group identities.
`run_role`, lines 338–411, either reuses that complete file or invokes the
role binary with its exact one-cover/eight-completion interval. `run_group`,
lines 414–449, runs owner then independent for the same group.
`validate_group`, lines 452–534, zips records in ascending completion order
and validates both records for every identity.

The full owner semantic validation is
`solb/certify_solb5_l1_x0.py::validate_owner_record`, lines 252–356; the
independent lockstep validation is `validate_independent_record`, lines
503–539. Finally
`replay_2/beta1_s2_j3/verify_beta1_s2_j3.py::main`, lines 52–128,
regenerates the census, checks every artifact binding, validates every group
in census order, requires pairwise-disjoint identities, and requires their
union to equal the exact beta-one identity set.

## Full pre-skip carrier

At lines 509–511 the semantic carrier being suppressed is:

```text
PreSkip = (
  parameters=(s=2,j=3,x=0),
  fixed Lambda loop and five special classes,
  complete sorted 8,780-cover census,
  complete sorted 1,756-cover quotient,
  cover_orbit and its exact sorted 25-loop representative,
  completion index in 0..79,
  regenerated Completion values[completion]=(
      split_mask,
      owner_bits,
      sorted selected-generator tuple
  ),
  exact expected completion tag,
  immutable design/incidence/transition tables,
  checkpoint line stream and final exact completed-identity set
)
```

The `Completion` is already present in the regenerated `values` vector even
though the skip precedes its local binding at line 514. If not skipped, those
fields determine the complete kernel
`(selected incidences,components,beta,component arc profile)`, instance
`(component_count,total_extra,block_count,raw and canonical factor counts,
instance digest)`, and full closure proof.

## Persisted substitute and every downstream read

The C++ membership test alone stores only the checkpoint owner row. The
substitute that is sufficient in the declared wrapper composition is the
final persisted pair:

```text
OwnerRecord = (
  schema,s,j,x,cover_orbit,completion,completion_tag,beta,status,
  component_arc_profile,
  instance=(
    component_count,total_extra,block_count,
    raw_factor_options,canonical_factor_options,sha256
  ),
  proof=(
    method,initial_states,initial_state_sha256,choice_rows,
    reachable_states,successor_arcs,accepting_states,max_reached_layer,
    ordered layers[
      consumed_edges,reachable_states,state_sha256,successor_arcs,dead_ends
    ]
  ),
  seconds
)

IndependentRecord = (
  schema,s,j,x,cover_orbit,completion,completion_tag,beta,status,
  transcript_sha256,instance_sha256,initial_states,
  initial_state_sha256,choice_rows,reachable_states,successor_arcs,
  accepting_states,max_reached_layer,layers
)
```

For the beta-one groups, downstream reads and checks all identity/tag/beta
and status fields; the complete component profile and instance shape; both
factor counts and instance digest; the proof method, initial state count and
digest, choice count, every ordered layer counter/digest, aggregate state and
arc totals, maximum layer, and accepting-state count; the independent
transcript and lockstep aggregate fields; record byte sizes and SHA-256
artifact bindings; per-group identity intervals; global identity
disjointness/union; and the final status census. Runtime `seconds` is
diagnostic and is not used to accept UNSAT.

## Four obligations

1. Initialization: the source census regenerates every identity.
2. Expansion: a missing-field checkpoint line is not inserted; every identity
   absent from the exact completed set executes normally from its regenerated
   completion carrier.
3. Prune: a skipped identity is represented by its final persisted
   owner/independent pair at the same replay site. Exact identity membership
   triggers the operational skip, but full-field validation and artifact
   readback are required before that substitute contributes to the aggregate.
4. Acceptance: the aggregate cannot pass unless every skipped or fresh record
   is well formed, UNSAT, lockstep-equal, and in the exact beta-one union.

Thus the binary's identity skip is safe only in the declared wrapper/validator
composition; it receives no standalone proof credit.
