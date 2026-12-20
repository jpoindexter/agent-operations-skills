---
name: aops-rollout
description: "Evaluate agent rollout readiness against unresolved risk, ownership and recovery evidence."
---

# Assess readiness to widen access

**Inputs.** Verified task evidence, exposure group, responsible owner and rollback path. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Map each proposed privilege to a specific tested behavior. Identify exclusions, unresolved failures and who can stop the run.
2. Choose the smallest reversible exposure. Define stop signals and which results still require review before rollout.
3. Verify rollback and ownership under the intended environment. Keep model quality, operational recovery and business uptake separate.

## Return

Return a scoped readiness decision, open evidence and next gate. Do not release or increase privileges.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A local success used simulated providers. It cannot authorize unattended production access.

## Sources

Dibia, PDF pp. 257–259 · Dibia, PDF pp. 340–343 · Gulli & Nawalgaria, PDF pp. 153–158 · Gulli & Nawalgaria, PDF pp. 288–290
