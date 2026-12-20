---
name: aops-fanout-review
description: "Integrate parallel review findings into a single actionable defect list without losing minority concerns."
---

# Combine independent specialist reviews

**Inputs.** Pinned artifact, review dimensions, allowed reviewers and common evidence format. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Allocate non-overlapping review questions against the same candidate. Keep reviewer conclusions independent until submission.
2. Normalize findings by underlying cause rather than wording. Require source location and effect, retain dissent and identify missing review coverage.
3. Resolve contradictory findings through reproduction. Recheck integrated changes on the new version and leave missing mandatory reviews open.

## Return

Return a deduplicated defect ledger with severity, evidence, unresolved coverage and a single integration owner.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Two reviewers report the same missing check in different terms. Count one cause while retaining both reproductions.

## Sources

Gulli & Nawalgaria, PDF pp. 148–149 · Gulli & Nawalgaria, PDF pp. 310–315 · Dibia, PDF pp. 60–62 · Dibia, PDF pp. 181–184
