---
name: aops-decompose
description: "Convert an approved outcome into a dependency map of independently verifiable pieces."
---

# Break an objective into dependent jobs

**Inputs.** One outcome, available evidence, constraints and capabilities. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Work backwards from the acceptance evidence. Name the smallest intermediate result needed for each missing fact.
2. For each job identify an owner capability, prerequisites, output and invalidation event. Link jobs only when one consumes another’s result.
3. Walk a blocked path. Remove accidental dependencies and mark which work can still change the outcome. Merge tasks that cannot be checked independently.

## Return

Return the dependency map with ready, waiting and completed items. For each waiting item name the evidence that would unblock it.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A launch checklist puts all writing after a retention study. Only claims about actual repeat use depend on that study.

## Sources

Dibia, PDF pp. 32–35 · Dibia, PDF pp. 62–65 · Dibia, PDF pp. 214–218 · Gulli & Nawalgaria, PDF pp. 281–284
