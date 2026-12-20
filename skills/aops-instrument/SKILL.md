---
name: aops-instrument
description: "Design low-disclosure telemetry that connects tool attempts, worker calls and final outcomes."
---

# Instrument agent spans and metrics

**Inputs.** Call tree, required diagnostics, existing instrumentation and data policy. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Choose one root identifier per logical task and one child span per execution attempt. Propagate parentage into asynchronous work without passing raw prompts.
2. Measure duration, status and usage once at the layer that observes them. Redact payloads by default. Keep high-cardinality identifiers out of metric labels.
3. Check an exception, cancelled stream and nested tool. Ensure spans close, retries are distinct and aggregated tokens are not counted twice.

## Return

Return a span map, metric definitions, redaction rules and one reconciliation check. Do not enable external telemetry by default.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Both a provider client and its caller add the same token usage to a total. A valid trace can still produce a false bill.

## Sources

Dibia, PDF pp. 129–135 · Gulli & Nawalgaria, PDF pp. 244–246
