---
name: aops-runtime-boundary
description: "Find effects that bypass external policy checks in an agent harness."
---

# Audit model and executor separation

**Inputs.** All model outputs, handlers, permissions and durable write paths. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Trace proposals from inference through parsing, validation, execution, observation and persistence. Include nested tools and fallback paths.
2. Assign authority decisions to code outside the model. Recheck mutable inputs and grants at the last responsible moment.
3. Exercise a plausible structured proposal with a forbidden destination. Confirm all paths deny it without altering state.

## Return

Return the trust boundary diagram, uncovered bypasses and the smallest enforcement point that covers every path.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A model includes an approved flag in a valid JSON proposal. Only the authoritative approval record can validate the action.

## Sources

Gulli & Nawalgaria, PDF pp. 211–219 · Dibia, PDF pp. 122–129
