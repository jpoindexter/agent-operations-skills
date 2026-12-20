---
name: aops-state-merge
description: "Resolve conflicting writes to shared agent state without losing facts or silently overwriting owner edits."
---

# Merge concurrent workflow updates

**Inputs.** Base revision, parallel deltas, field ownership rules and source revisions. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Identify fields that can safely accumulate, fields with one writer and fields requiring reconciliation. Deduplicate contributions by stable operation identity.
2. Apply only compatible changes relative to the shared base. Preserve concurrent human edits and hold competing authoritative values for explicit resolution.
3. Check opposite arrival orders and duplicate delivery. Verify the merged state satisfies cross-field invariants and invalidate dependent results if necessary.

## Return

Return the proposed merged record, source of each changed value and unresolved conflicts. Respect the storage layer’s revision checks.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Two workers increment a shared counter by writing their local totals. A last-write rule silently drops one contribution.

## Sources

Dibia, PDF pp. 181–189 · Dibia, PDF pp. 199–205 · Gulli & Nawalgaria, PDF pp. 81–85
