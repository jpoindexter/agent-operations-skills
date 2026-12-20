---
name: aops-examples
description: "Select compact examples that teach a decision boundary without leaking test answers."
---

# Curate prompt demonstrations

**Inputs.** Real failure classes, allowed formats and a separate evaluation pool. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Choose a conventional success and a close counterexample where one changed fact changes the action. Remove unique identifiers and answer keys.
2. Include a legitimate alternative phrasing or result. State the reason for the distinction without encoding incidental wording as a rule.
3. Evaluate paraphrases and reversed conditions outside the examples. Remove demonstrations that increase copying or introduce unsupported facts.

## Return

Return the smallest useful example set, rule each example teaches and held-out checks. Keep evaluation labels inaccessible to the agent.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Every example involves a refund. The worker starts treating delivery delays as refund requests.

## Sources

Gulli & Nawalgaria, PDF pp. 45–48 · Gulli & Nawalgaria, PDF pp. 151–153 · Dibia, PDF pp. 288–291
