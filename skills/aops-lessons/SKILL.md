---
name: aops-lessons
description: "Capture an incident as a narrow repeatable check before changing shared procedures."
---

# Turn a failure into a regression case

**Inputs.** Verified incident, smallest triggering input and expected safe behavior. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Remove identifying details and irrelevant steps while retaining the condition that caused the failure. Keep the original incident reference private.
2. Define an independent assertion and a contrasting valid example. Record the version affected and the scope of any policy lesson.
3. Confirm the old behavior fails and the corrected path succeeds when feasible. Route the example to development tests, never a fresh holdout.

## Return

Return a minimal replay case, expected effects, evidence of reproduction and proposed owner. Keep global rules unchanged.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A temporary outage becomes a universal rule to refuse a provider. Preserve the bounded failure and recovery condition instead.

## Sources

Gulli & Nawalgaria, PDF pp. 152–153 · Gulli & Nawalgaria, PDF pp. 267–268 · Gulli & Nawalgaria, PDF pp. 310–315
