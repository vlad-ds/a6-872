# PRUNE CERTIFICATE — P1-R0R1-COMPLETE-TYPE-GATE

**Verdict:** FAILED  
**Severity:** potential false zero  
**Category:** DIRECT (terminal empty-stream verdict gate)  
**Family status:** STOPPED at this site

## Identity and scope

- Production source: `pro/r0r1/superperm_certificate_pipeline/r0_r1_plugin.py`
- Metadata parser: `_load_meta`, lines 107–113
- Verdict site: `run_cell`, lines 156–168
- Exact cell scope: every cell and beta branch passed through the generic
  `r0_r1_plugin:run_cell` interface
- Stage: after filtering the declared stream, before the result is returned to
  `pipeline.py`

This is not a mathematical R0 or R1 predicate. It is the final gate that turns
an empty retained frontier into `UNSAT`.

## Incoming schema and downstream reads

The incoming sidecar is an unvalidated JSON object. The gate reads:

- `cell_id`;
- presence of `complete`;
- optional `candidate_count`;
- optional `generator` and `stage_counts`.

The candidate stream separately supplies every `R0Candidate` field. At this
site the downstream verdict logic reads only `counts["residuals"]` and
`bool(meta["complete"])`. `pipeline.py` accepts the returned `UNSAT` token as a
valid cell result.

No JSON Schema validator or Python type check is applied to `complete`.

## Exact implementation predicate

```python
complete = bool(meta["complete"])
if counts["residuals"]:
    verdict = "UNKNOWN"
elif complete:
    verdict = "UNSAT"
else:
    verdict = "UNKNOWN"
```

There is no tie-breaking. The predicate runs after the whole stream is
consumed and after an optional candidate-count equality check.

## Required carrier claim

The required direct implication is:

```text
empty retained frontier AND sidecar complete is exactly JSON boolean true
    => the producer's declared finite universe was complete
    => UNSAT may be returned.
```

At minimum, values other than the JSON boolean `true` must not authorize the
conclusion.

## Independent negative control

`receipts/check_r0r1_complete_type_confusion.py` supplies an independently
specified empty candidate stream and two sidecars differing only in the JSON
type of `complete`.

Observed with stock `/usr/bin/python3`:

```json
{
  "boolean_false_input_complete": false,
  "boolean_false_verdict": "UNKNOWN",
  "defect": "string complete='false' is coerced with bool(value) and authorizes UNSAT",
  "status": "DEFECT_CONFIRMED",
  "string_false_input_complete": true,
  "string_false_verdict": "UNSAT"
}
```

The string `"false"` is truthy in Python. `_load_meta` checks only that the key
exists, so the malformed/incompatible sidecar reaches the terminal gate and
authorizes `UNSAT`.

## Frozen-run blast-radius check

All five staged `runs_r0/r0_generated/e1_l3_s{5,6,7,8,9}_j1.meta.json`
sidecars encode `complete` as the JSON boolean `true`, not a string. Thus this
negative control does **not** show that those five historical outputs were
misclassified through this type confusion. It shows that the generic
interface and its advertised fail-closed trust boundary accept an invalid
sidecar type. The tool-level statement must be narrowed or the gate repaired;
the frozen cells need not be reopened for this defect alone if their exact
sidecar hashes remain bound.

## Four program-point obligations

1. **Initialization:** not established by this gate; it is delegated to the
   producer and its sidecar.
2. **Expansion closure:** not applicable to this terminal gate.
3. **Prune preservation:** **fails as an implementation contract.** The gate
   accepts a value outside the declared boolean semantics and can treat an
   unsigned/incomplete stream as complete.
4. **Acceptance/terminal emptiness:** **fails.** The empty abstract language is
   promoted to `UNSAT` without a well-typed completeness witness.

## Composition and production order

The candidate-count check does not repair the defect: an incomplete empty
stream can truthfully contain zero rows. Earlier R0/R1 predicates also cannot
repair it because they do not establish producer completeness. The issue is
tied to the literal production order and occurs at the final verdict boundary.

## Conclusion

The direct certificate fails. The generic R0/R1 family must not return a
proof-bearing `UNSAT` until the sidecar is schema-validated or the code requires
`meta["complete"] is True` and binds that assertion to a certified producer.
The local conflict predicates may still be useful as one-way filters, but no
further family certification was completed after this fail-fast result.
