---
name: aops-shutdown
description: "Plan a graceful stop during queued or in-flight agent operations."
---

# Drain a worker without losing work

**Inputs.** Active claims, outstanding operations, lease duration and shutdown deadline. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Stop acquiring work before signalling tasks. Decide which read-only operations can finish and which operations need immediate cancellation.
2. Persist the intent and available evidence for interrupted effects. Close handles and release claims only when another worker can safely take over.
3. Test a stop during receipt storage and a second stop request. Confirm restart reconciles before sending anything again.

## Return

Return a drain sequence, timeout disposition and list of tasks requiring reconciliation. Do not stop a live service without authority.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A worker releases its claim before persisting a remote receipt. Its replacement can repeat the external effect.

## Sources

Gulli & Nawalgaria, PDF pp. 223–227 · Dibia, PDF pp. 97–98
