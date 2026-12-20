---
name: aops-adapter
description: "Verify that a provider switch preserves message, tool and error semantics."
---

# Check provider adapter equivalence

**Inputs.** Two adapters and approved input/output fixtures with expected behavior. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Map roles, structured output, tool identifiers, streaming fragments, refusal and finish states to the host contract.
2. Round-trip representative fixtures including parallel calls and incomplete output. Identify fields that an adapter drops or invents.
3. Compare error classes and accounting against the original. Mark a required unsupported capability as incompatible instead of silently degrading it.

## Return

Return a compatibility table, minimal failing case and blocked migration steps. Do not change routing or run paid requests.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A provider signals output truncation but the adapter marks the message complete. Downstream tools must not execute it.

## Sources

Gulli & Nawalgaria, PDF pp. 54–58 · Gulli & Nawalgaria, PDF pp. 76–78 · Gulli & Nawalgaria, PDF pp. 99–105
