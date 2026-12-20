---
name: aops-tool-loop
description: "Wire a model response to a tool result and back to the same conversation."
---

# Implement a bounded tool conversation

**Inputs.** Model message format, callable tools, limit and policy. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Identify whether the response is final, incomplete, refused or contains one or more tool calls. Do not execute a partial stream.
2. Parse each completed call, validate the capability and correlate its result with the original call identifier. Persist failed calls as explicit results.
3. Return results under the correct roles. Stop on repeated calls with no new evidence, terminal output or a depleted allowance.

## Return

Return the message sequence, per-call outcomes and stopping reason. Never invent a tool result to fill a missing response.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Two same-name calls request different records. Pairing results by tool name swaps their evidence.

## Sources

Gulli & Nawalgaria, PDF pp. 35–38 · Gulli & Nawalgaria, PDF pp. 54–58 · Dibia, PDF pp. 95–107
