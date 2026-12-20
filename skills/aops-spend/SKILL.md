---
name: aops-spend
description: "Compute observed cost, outstanding exposure and safe remaining capacity across related workers."
---

# Reconcile delegated execution costs

**Inputs.** Account period, rates, settled usage, reservations, fees, ceiling and reserve. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Normalize currency, time boundaries and units. Tie child calls to parent requests and reconcile duplicates before summing.
2. Compute headroom under both account limits and protected balance. Count unbilled exposure once. Treat stale balances or unknown prices as unknown capacity.
3. Compare local records with authoritative usage. Separate an application estimate from any provider-enforced guarantee. Keep disputed charges open.

## Return

Return settled cost, pending maximum, available headroom and missing proof. Never make a spend decision from an incomplete ledger.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A monthly dashboard resets before a longer grant ends. Resetting the local counter would double the authorized allowance.

## Sources

Dibia, PDF pp. 83–85 · Dibia, PDF pp. 129–135 · Gulli & Nawalgaria, PDF pp. 104–105 · Gulli & Nawalgaria, PDF pp. 179–180 · Gulli & Nawalgaria, PDF pp. 258–259
