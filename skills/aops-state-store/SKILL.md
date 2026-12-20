---
name: aops-state-store
description: "Check that saved step position, state and ownership survive a process change as a coherent unit."
---

# Qualify a durable checkpoint store

**Inputs.** Checkpoint fields, storage guarantees, tenant keys, writer topology and recovery requirements. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Define one versioned record for task position, data and outstanding effects. Identify the atomic commit boundary and how a stale writer is rejected.
2. Compare required ownership and restart behavior with the current store. Keep a local store when it suffices. Require shared durability only when workers must resume elsewhere.
3. On an authorized disposable record check interruptions between field updates, simultaneous writers and reopen from a new process. Verify either the complete previous state or the complete next state appears.

## Return

Return the store decision, atomicity evidence, stale writer result and remaining recovery risks. Reconcile external effects separately.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A restart loads the new step number with the previous step’s payload. Both reads succeed while the recovered state is invalid.

## Sources

Gulli & Nawalgaria, PDF pp. 85–86 · Gulli & Nawalgaria, PDF pp. 257–258 · Dibia, PDF pp. 189–194
