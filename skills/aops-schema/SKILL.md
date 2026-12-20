---
name: aops-schema
description: "Reject malformed or internally inconsistent machine-readable responses before routing work."
---

# Validate structured agent output

**Inputs.** Response contract, valid examples and downstream invariants. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Specify required fields, enums, optional values and explicit unknown or refusal variants. Decide which combinations are impossible.
2. Validate decoded data then check cross-field relationships and cited source identifiers. Treat truncated content as incomplete.
3. Test a valid alternate response and a misleading response that passes structural validation. Stop before side effects on either validation failure.

## Return

Return the accepted normalized value or a field-level rejection with the exact unmet rule. Never silently coerce a missing status into approval.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A record marked delivered has a null destination receipt. It parses but cannot prove delivery.

## Sources

Dibia, PDF pp. 100–104 · Gulli & Nawalgaria, PDF pp. 57–59 · Gulli & Nawalgaria, PDF pp. 68–69
