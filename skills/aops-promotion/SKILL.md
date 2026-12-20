---
name: aops-promotion
description: "Decide whether an agent failure needs a prompt edit, a tool change, a runtime guard or model-level learning."
---

# Choose the right improvement mechanism

**Inputs.** Representative failures, existing capabilities, independent measurements and permitted data use. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Classify the cause as missing evidence, unsupported action, confusing instruction, enforcement gap or repeatable reasoning limitation.
2. Select the least invasive change capable of correcting that cause. Keep safety invariants outside learned behavior. Require authorized data and an independent score before considering model training.
3. Define a decisive comparison against the current approach. Predict which failures should remain and reject a broader intervention without supporting evidence.

## Return

Return the improvement target, excluded alternatives, comparison set and reason to stop. Never start training from an evaluation request.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A missing database field cannot be repaired by optimizing the model’s prompt against guessed answers.

## Sources

Dibia, PDF pp. 286–292 · Gulli & Nawalgaria, PDF pp. 293–297 · Gulli & Nawalgaria, PDF pp. 317–323 · Gulli & Nawalgaria, PDF pp. 331–337
