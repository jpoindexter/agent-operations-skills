---
name: aops-prompt-regression
description: "Determine whether an instruction edit improved behavior across a fixed evaluation set."
---

# Compare two prompt revisions

**Inputs.** Old and proposed instruction, representative cases and acceptance dimensions. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Pin all other controllable variables, including evidence, model configuration and available tools. Define unacceptable regressions in advance.
2. Run permitted comparisons on matched inputs. Blind the reviewer to version names and record variability across attempts where available.
3. Inspect paired wins, losses and ties by failure class. Keep prior behavior when a critical regression survives or evidence is insufficient.

## Return

Return a version comparison, changed failures and promotion or rollback recommendation. Do not switch production instructions.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Average formatting improves while one privacy constraint fails. The candidate cannot be promoted on average score.

## Sources

Gulli & Nawalgaria, PDF pp. 48–51 · Gulli & Nawalgaria, PDF pp. 125–129 · Dibia, PDF pp. 290–291
