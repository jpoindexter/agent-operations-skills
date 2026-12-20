---
name: aops-supervisor
description: "Specify watchdog behavior for a crashed, intentionally stopped or repeatedly failing worker process."
---

# Bound worker restart behavior

**Inputs.** Exit reason, restart history, checkpoint validity and operator intent. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate clean shutdown, explicit cancellation, transient crash and permanent startup failure. Check that the old owner is gone.
2. Apply a bounded restart window with increasing delay. Revalidate permission and reconcile pending effects before resuming the job.
3. Exercise a crash loop and an intentional stop. Require an observable final stopped state when recovery is unsafe or the limit is reached.

## Return

Return a restart decision table with reasons, maximum attempts and escalation evidence. Never start or stop services from this assessment.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A deliberate stop returns a nonzero exit code. Restarting it would undo the owner’s decision.

## Sources

Gulli & Nawalgaria, PDF pp. 222–226 · Gulli & Nawalgaria, PDF pp. 257–258
