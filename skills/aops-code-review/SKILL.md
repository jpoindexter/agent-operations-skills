---
name: aops-code-review
description: "Find material defects in a proposed diff without letting the author grade its own solution."
---

# Review an agent-generated patch

**Inputs.** Base and candidate revisions, task contract, diff and verification results. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Trace changed behavior from the actual entry point to its effects. Check removed validations, unintended scope and changed test expectations.
2. Prioritize findings that can be demonstrated by a concrete input, race or state transition. Link each finding to a location and user consequence.
3. Check the strongest disconfirming example. Identify untested paths and distinguish observed defects from risks. Keep the patch untouched during review.

## Return

Return ordered defects with reproduction and proposed checks, or an explicit no-findings result with coverage gaps. Preserve separate merge authority.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A passing suite changed its expected result to match a regression. Recheck the original contract.

## Sources

Dibia, PDF pp. 372–376 · Gulli & Nawalgaria, PDF pp. 87–88 · Gulli & Nawalgaria, PDF pp. 281–285 · Gulli & Nawalgaria, PDF pp. 310–315
