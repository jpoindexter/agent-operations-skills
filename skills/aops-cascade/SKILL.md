---
name: aops-cascade
description: "Prevent a failing agent or service from exhausting shared capacity or contaminating downstream work."
---

# Contain a dependency failure

**Inputs.** Dependency map, observed error, downstream consumers and available limits. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Locate the first failed dependency and trace which consumers rely on its output. Separate missing results from verified empty ones.
2. Suspend dependent dispatches and repeated retries. Preserve unrelated projects and allow a bounded authorized probe only when recovery conditions are met.
3. Check recovery using fresh evidence. Revalidate affected results before allowing consumers to resume. Keep the failed window visible in reporting.

## Return

Return the affected set, isolation action, safe continuation and recovery criterion. Do not disable unrelated services.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

An unavailable search service returns an empty list. Downstream workers must not conclude there are no customer complaints.

## Sources

Gulli & Nawalgaria, PDF pp. 207–209 · Gulli & Nawalgaria, PDF pp. 222–226 · Dibia, PDF pp. 333–340
