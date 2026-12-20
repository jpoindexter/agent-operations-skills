---
name: aops-stall
description: "Recognize a stalled correction loop despite changing logs or rewritten responses."
---

# Detect repeated failures across attempts

**Inputs.** Attempts, normalized failure details, remaining budget and initial target. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Extract the stable failed condition, affected object and version. Exclude timestamps and cosmetic text from the comparison.
2. Compare consecutive attempts and repeating cycles. Treat newly resolved constraints or new evidence as progress even if status stays red.
3. Apply the authorized no-progress limit. Stop repetition and preserve the best verified state when the same cause recurs.

## Return

Return the failure signature, attempts affected, material differences and what evidence would justify a different approach.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Each retry emits a fresh trace ID but fails the same assertion. Comparing whole logs conceals the cycle.

## Sources

Gulli & Nawalgaria, PDF pp. 264–267 · Dibia, PDF pp. 205–209 · Dibia, PDF pp. 215–219
