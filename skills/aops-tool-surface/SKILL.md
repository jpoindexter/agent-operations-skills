---
name: aops-tool-surface
description: "Redesign a confusing or excessively powerful set of agent tools around real tasks."
---

# Design tools at the right granularity

**Inputs.** Failed call traces, common requests and maximum allowed effects. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Group failures by wrong selection, guessed arguments and unnecessary round trips. Identify when a generic tool exposes too much power.
2. Assign each operation a purpose, small input domain, disjoint names and observable result. Separate read, preview and commit when they carry different risks.
3. Replay ambiguous requests against declarations alone. Check whether a caller can select the right operation without knowing implementation details.

## Return

Return the revised tool catalog and a before/after selection test. Retire a capability only after locating callers.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A single manage-order tool performs lookup or cancellation depending on an optional flag. Ambiguity can trigger the wrong effect.

## Sources

Dibia, PDF pp. 104–107 · Dibia, PDF pp. 291–292 · Dibia, PDF pp. 366–370 · Gulli & Nawalgaria, PDF pp. 68–70
