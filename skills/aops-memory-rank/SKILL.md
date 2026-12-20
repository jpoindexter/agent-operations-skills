---
name: aops-memory-rank
description: "Decide how relevance, age and frequency should affect recall among already eligible memories."
---

# Test how memories rank over time

**Inputs.** Approved records, query time, retrieval history, current authority and labeled relevance cases. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Exclude revoked, expired and superseded facts before scoring. Separate durable constraints from temporary preferences. Identify what a genuine use means apart from retrieval itself.
2. Compare a relevance-only baseline against a recency or frequency rule using the same available history as of each query. Include a rare binding exception and a recent but unrelated note.
3. Inspect which relevant records drop out of the retrieval window. Reject a rule that amplifies automatic reads, forgets mandatory constraints or uses future events to improve past scores.

## Return

Return a ranking policy, changed results and evidence for keeping or rejecting it. Ranking alone never grants access or deletes a record.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A nightly job retrieves a stale preference every hour. Counting each read as endorsement pushes it ahead of the latest user correction.

## Sources

Gulli & Nawalgaria, PDF pp. 163–169 · Gulli & Nawalgaria, PDF pp. 174–175 · Dibia, PDF pp. 111–116
