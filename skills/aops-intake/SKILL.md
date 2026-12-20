---
name: aops-intake
description: "Process file or webhook arrivals without losing, duplicating or misrouting records."
---

# Claim complete inbound work

**Inputs.** Inbound record, trusted producer, target project and processing ledger. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Verify provenance, completeness and scope before parsing. Quarantine ambiguous ownership and reject unsupported formats visibly.
2. Claim the stable source version atomically. Record accepted, held and duplicate outcomes separately. Do not advance a global cursor past an unrecorded failure.
3. Reconcile source counts against completed, pending and rejected records. Reprocess genuinely changed versions only under current consent.

## Return

Return the intake disposition, claimed identity and destination or quarantine reason. Do not delete original evidence.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A new file reuses yesterday’s name with different content. Filename alone cannot determine duplication.

## Sources

Gulli & Nawalgaria, PDF pp. 229–231 · Gulli & Nawalgaria, PDF pp. 255–258 · Dibia, PDF pp. 189–194
