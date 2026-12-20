---
name: aops-wake
description: "Design how a recurring worker learns that something changed without unnecessary model calls."
---

# Choose an event source or timer

**Inputs.** Available event producers, delivery guarantees, delay tolerance and backlog behavior. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Identify the source of truth and the lowest-cost change signal. Prefer real events when reliable. Use bounded polling when there is no producer.
2. Persist a cursor or stable event identity. Account for missed intervals, identical timestamps, out-of-order delivery and idle periods.
3. Verify recovery after downtime and zero paid calls on an unchanged source. Avoid treating timer ticks as new customer events.

## Return

Return the trigger design, catch-up policy, idle behavior and evidence needed to verify it.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A folder scan sees a file while it is still being written. Wait for a stable version before claiming work.

## Sources

Gulli & Nawalgaria, PDF pp. 220–226 · Gulli & Nawalgaria, PDF pp. 255–257
