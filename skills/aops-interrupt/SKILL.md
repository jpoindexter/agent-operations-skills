---
name: aops-interrupt
description: "Process a correction, cancellation or reassignment while a worker is still running."
---

# Pause or redirect active work

**Inputs.** Control event, active work identity and outstanding side effects. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Distinguish a pause, replacement instruction and permanent stop. Mark affected attempts ineligible to commit before signaling workers.
2. Preserve verified partial results. Reconcile already-started effects and discard stale outputs even if a new attempt has begun.
3. Acknowledge the control only when the worker or authoritative state confirms it. Resume with fresh bounds and compatible evidence.

## Return

Return what stopped, what already happened, reusable work and exactly what the replacement may do.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A user pauses and immediately resumes. A late reply from the original run cannot update the new task.

## Sources

Dibia, PDF pp. 86–90 · Dibia, PDF pp. 97–98 · Dibia, PDF pp. 233–235 · Gulli & Nawalgaria, PDF pp. 226–228
