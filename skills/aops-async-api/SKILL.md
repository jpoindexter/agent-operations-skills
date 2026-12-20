---
name: aops-async-api
description: "Design a request and status API for work that outlives a client connection."
---

# Expose durable asynchronous jobs

**Inputs.** Client timeout, workflow states, identity model and expected result size. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate job acceptance from successful completion. Persist the request before returning a scoped handle.
2. Specify authorized status, cancellation, progress and result retrieval. Preserve terminal states across reconnects and expired clients.
3. Test a lost acceptance response, duplicate request and another account requesting the handle. Confirm disconnect semantics are explicit.

## Return

Return the API contract, transition table and error cases. Distinguish queued, executing, awaiting input and verified results.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

An accepted request returns success to a client that displays Done. Surface the pending job state instead.

## Sources

Gulli & Nawalgaria, PDF pp. 252–258 · Dibia, PDF pp. 223–226 · Dibia, PDF pp. 238–241
