---
name: aops-evaluation-backlog
description: "Decide which agent failures should change the roadmap and which belong in test maintenance."
---

# Turn evaluation failures into a repair queue

**Inputs.** Repeated scored runs, issue frequency, user impact and test provenance. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate evaluator mistakes, missing coverage and real workflow failures. Group symptoms by earliest actionable cause.
2. Rank by customer consequence, recurrence and confidence. Preserve rare critical defects even if they barely affect an average.
3. Link each proposed fix to a failing case and a contrasting success. Record what result would close it and when to revisit uncertain evidence.

## Return

Return a prioritized queue with owners, evidence, release blockers and evaluator repairs. Do not post or change external cards without authority.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A noisy judge rejects valid paraphrases. Tuning the writer to mimic exact wording targets the wrong system.

## Sources

Gulli & Nawalgaria, PDF pp. 151–153 · Gulli & Nawalgaria, PDF pp. 246–251 · Gulli & Nawalgaria, PDF pp. 310–315 · Dibia, PDF pp. 285–288
