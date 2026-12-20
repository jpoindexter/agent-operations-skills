---
name: aops-progress
description: "Detect stalled reasoning after an agent step and choose continuation, replanning or a stop."
---

# Judge whether a step made progress

**Inputs.** Before and after state, unmet criteria and remaining allowance. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Identify what changed in the environment or what uncertainty was removed. Ignore changes in wording alone.
2. Classify the last move as completion, useful partial evidence, a failed assumption or repetition. Attach the supporting observation.
3. Retain valid work. Replan only the affected dependency when the premise fails. Stop unchanged repetition or missing authority.

## Return

Return the change, outstanding condition and one justified transition. Include a stop reason when no move can add evidence.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A new report repeats the same unknown count with stronger language. The uncertainty has not changed.

## Sources

Dibia, PDF pp. 214–219 · Dibia, PDF pp. 295–297 · Gulli & Nawalgaria, PDF pp. 264–267
