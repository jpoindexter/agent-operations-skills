---
name: aops-plan-check
description: "Check a proposed sequence of actions against actual capabilities, prerequisites and limits before dispatch."
---

# Validate a model-generated execution plan

**Inputs.** Candidate plan, trusted objective, registered capabilities and current authority. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Resolve each proposed owner and operation against the live registry. Mark invented tools, hidden assumptions and circular dependencies.
2. Check the inputs each step will actually receive, side effects of every path and maximum cumulative exposure. Reserve no capacity merely from a model assertion.
3. Evaluate whether the terminal artifacts would satisfy the objective. Return invalid steps for bounded replanning while preserving valid independent work.

## Return

Return a step-level allow, hold or reject report with missing prerequisites. A valid plan remains subject to runtime checks.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A final step assumes an upload capability that the earlier plan only proposed creating. The dependency is unresolved.

## Sources

Dibia, PDF pp. 199–205 · Dibia, PDF pp. 214–219 · Gulli & Nawalgaria, PDF pp. 212–217 · Gulli & Nawalgaria, PDF pp. 281–283
