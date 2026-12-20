---
name: aops-purchase
description: "Audit the difference between shopping intent, a concrete order and permission to pay."
---

# Specify a delegated purchase mandate

**Inputs.** Owner’s constraints, proposed basket, currency and available transaction evidence. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate permission to research offers from authority to place an order. Bind merchant, items, total including fees, delivery and expiry.
2. Compare the final basket with the approved terms. Flag substitutions, new recurring terms, changed recipients or uncertain currency conversions.
3. Require a matching, unspent authorization and independent receipt before marking settled. Reconcile any unknown outcome first.

## Return

Return a proposed mandate or discrepancy report. Never purchase, transmit payment details or grant payment authority from this review.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A discount lowers the total while adding automatic renewal. The lower price does not cover the new obligation.

## Sources

Gulli & Nawalgaria, PDF pp. 114–117 · Dibia, PDF pp. 83–85
