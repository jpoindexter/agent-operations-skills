---
name: aops-context-budget
description: "Budget an agent request when tool traces, long documents or repeated instructions exceed available context."
---

# Fit evidence into a context window

**Inputs.** Actual serialized request, capacity, required output space and source priorities. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Measure instructions, evidence, tool definitions and history separately using the host’s accounting units. Reserve output and protocol overhead first.
2. Drop redundant trace detail before shortening evidence. Retain all active constraints, unresolved effects and cited exceptions. Retrieve large supporting sections on demand.
3. Remeasure the serialized request. On matched examples compare structured excerpts with recent history at the same limit. Stop if a mandatory condition disappears or the output loses support.

## Return

Return the allocation, omitted material, remaining headroom and any required split. Never treat a byte limit as a token limit.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

An apparently short prompt fits by character count but exceeds the endpoint limit after escaping and schema insertion.

## Sources

Dibia, PDF pp. 137–144 · Dibia, PDF pp. 219–220 · Gulli & Nawalgaria, PDF pp. 216–218 · Gulli & Nawalgaria, PDF pp. 297–299
