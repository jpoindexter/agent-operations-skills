---
name: aops-diagnose
description: "Determine whether a failure belongs to context, tooling, orchestration, evaluation or the model."
---

# Localize an agent failure

**Inputs.** Failed instance, expected outcome, available tools and a nearest success. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Find the first point where required evidence or capability became unavailable. Check that the grading rule itself is valid.
2. Classify what the agent knew, what it could execute and what the controller permitted. Compare against a nearby successful case.
3. Choose one discriminating check before proposing a model or architecture change. Prefer the narrowest fix that predicts an outcome change.

## Return

Return a failure location, competing explanation, discriminating test and smallest supported repair.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

An agent is blamed for refusing a task whose required tool was never registered. Confirm availability first.

## Sources

Dibia, PDF pp. 287–300 · Gulli & Nawalgaria, PDF pp. 211–219
