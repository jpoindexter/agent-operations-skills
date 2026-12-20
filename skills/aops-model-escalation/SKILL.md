---
name: aops-model-escalation
description: "Design a quality-triggered second model attempt for a read-only task under an existing authorization."
---

# Bound escalation between models

**Inputs.** Permitted models, independent failure signal, source restrictions, uncertain effects and cost limits. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Specify a checkable failure that a stronger route could repair. Exclude permission failures, missing facts, unresolved writes and provider outages requiring reconciliation.
2. Before switching, check the destination can receive the minimum context and reserve the combined maximum cost. Respect retry limits and stop if a second call is unapproved.
3. Measure how often escalation rescues an actual failure and loses an earlier correct answer. Compare against direct use of the stronger route including both attempts and waiting time.

## Return

Return the trigger, stop conditions, approved context and comparison. Leave execution off when the boundary or evidence is unknown.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A slower model sees the same missing source. Paying twice cannot establish a fact absent from both inputs.

## Sources

Dibia, PDF pp. 287–290 · Gulli & Nawalgaria, PDF pp. 99–106
