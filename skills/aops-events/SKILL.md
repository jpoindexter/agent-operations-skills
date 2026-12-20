---
name: aops-events
description: "Define the contract between a running agent and an interface that must reconnect or receive controls."
---

# Design an agent event stream

**Inputs.** Event producers, required controls, persistent state and ordering guarantees. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Choose a one-way stream plus commands when updates dominate, or bidirectional transport when interleaved controls require it.
2. Give each event a run, sequence, type and visibility. Distinguish disposable activity from durable results and command acknowledgments.
3. Reconnect after a gap. Read authoritative state before replaying newer events and ignore duplicate or obsolete frames.

## Return

Return an event schema, reconnect protocol and example transition from running to verified. Exclude private model reasoning.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A progress event arrives after the completion event. Out-of-order delivery must not reopen the job.

## Sources

Dibia, PDF pp. 95–97 · Dibia, PDF pp. 223–226 · Dibia, PDF pp. 238–241 · Gulli & Nawalgaria, PDF pp. 286–287
