---
name: aops-idempotency
description: "Prevent repeated deliveries or concurrent attempts from applying one business effect twice."
---

# Design a duplicate-safe effect

**Inputs.** Business operation, recurrence boundary, payload and destination guarantees. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Choose an identity stable across attempts but different for separate intended actions. Include tenant and effect type. Bind it to a payload digest.
2. Reserve one operation record before dispatch. Return the existing outcome for matching duplicates. Reject a conflicting payload under the same identity.
3. Test concurrent delivery and a lost acknowledgment. If the destination cannot reconcile an ambiguous write, hold it for human resolution.

## Return

Return the key definition, duplicate behavior, reconciliation path and limits of the guarantee.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A random new key on each retry makes the same action appear to be a new purchase.

## Sources

Gulli & Nawalgaria, PDF pp. 256–258 · Dibia, PDF pp. 191–194
