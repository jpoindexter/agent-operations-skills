---
name: aops-holdout
description: "Detect benchmark contamination and prevent test cases from becoming prompt examples or training material."
---

# Protect evaluation independence

**Inputs.** Case origins, development history, reviewer access and evaluation purpose. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Partition by shared source, event or customer before splitting examples. Check paraphrases and near-duplicates across partitions.
2. Inventory who saw cases, labels, prompts and traces. Mark uncertain exposure. Retire compromised cases from independent scoring.
3. Reserve fresh cases before the next iteration. Test whether grading signals can leak through names, ordering, logs or metadata.

## Return

Return a split manifest, exposure findings and defensible claims for each subset. Keep labels outside worker access.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Two rewritten versions of the same ticket appear in training and evaluation. Split by ticket family.

## Sources

Dibia, PDF pp. 282–284 · Gulli & Nawalgaria, PDF pp. 125–129 · Gulli & Nawalgaria, PDF pp. 151–153
