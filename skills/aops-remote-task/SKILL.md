---
name: aops-remote-task
description: "Track a long-running delegated task across lost connections and out-of-order agent updates."
---

# Reconcile a remote agent task

**Inputs.** Remote capability description, local task ID, remote task and conversation identifiers. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Verify remote identity and permitted scope. Store the remote task identifier before interpreting any streamed result.
2. Reattach by task after disconnect. Keep requests for input distinct from failure and completion. Handle cancellations and reordered updates against authoritative state.
3. Verify returned artifacts and their ownership before closing the local work. Reconcile an unknown submission before creating a replacement.

## Return

Return the local-to-remote mapping, latest confirmed transition, outstanding input and safe resume point.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

One remote conversation includes two requests. Reopening its latest message cannot identify the correct task.

## Sources

Dibia, PDF pp. 303–305 · Dibia, PDF pp. 316–322 · Gulli & Nawalgaria, PDF pp. 111–113 · Gulli & Nawalgaria, PDF pp. 286–287
