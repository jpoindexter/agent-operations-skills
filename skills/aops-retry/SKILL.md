---
name: aops-retry
description: "Choose between retry, repair, reconciliation and escalation after a tool failure."
---

# Classify failures before retrying

**Inputs.** Error, attempt count, deadline and known effect status. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. First establish whether the effect occurred. Reconcile unknown writes before considering another attempt.
2. Classify temporary unavailability, invalid arguments, exhausted limits and denied authority. Only retry temporary faults when explicitly permitted.
3. Bound delay and attempts by remaining time and cost. Preserve operation identity, respect server wait guidance and record the reason for stopping.

## Return

Return one disposition and the earliest safe next step. Do not substitute providers or expand permissions on failure.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

An access denial repeats five times. Additional retries cannot restore a revoked credential.

## Sources

Gulli & Nawalgaria, PDF pp. 66–67 · Gulli & Nawalgaria, PDF pp. 83–85 · Dibia, PDF pp. 218–219
