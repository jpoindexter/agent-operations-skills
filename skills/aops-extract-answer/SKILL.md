---
name: aops-extract-answer
description: "Find the authoritative answer in a transcript with tool results, drafts and multiple speakers."
---

# Identify the answer being graded

**Inputs.** Ordered events, candidate task and output contract. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Determine whether the target is a final message, saved artifact or external state. Filter unrelated tasks, quoted text and superseded attempts.
2. Resolve the accepted candidate by actor and version. Keep intermediate tool observations as evidence rather than treating them as the final answer.
3. Check an empty closing message, a quoted response and a late correction. Abstain on ambiguous authorship or conflicting terminal candidates.

## Return

Return the exact graded target reference, extraction rule, exclusions and unresolved conflicts. Preserve the original events.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A tool computed the right value but the customer-facing reply states the wrong value. Grade the requested reply.

## Sources

Dibia, PDF pp. 263–267 · Gulli & Nawalgaria, PDF pp. 244–246 · [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
