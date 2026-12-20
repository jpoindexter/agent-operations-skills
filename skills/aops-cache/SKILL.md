---
name: aops-cache
description: "Avoid repeated fetches while preserving source freshness and access controls."
---

# Validate a reusable source cache

**Inputs.** Source identity, project, revision, request parameters and freshness rule. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Define the cache key from source, scope and transformation version. Keep authorization checks independent of a prior successful read.
2. Verify completeness and integrity before reuse. Publish a new entry atomically only after successful validation.
3. Check concurrent reads, revoked access, partial writes and changed revisions. Never serve stale facts as current silently.

## Return

Return hit, refresh or blocked status with the reason and source age. Reuse an existing entry only when currently authorized.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A matching URL returns different records for different accounts. URL-only caching crosses tenants.

## Sources

Dibia, PDF pp. 348–350 · Gulli & Nawalgaria, PDF pp. 215–217
