---
name: aops-judge
description: "Check whether an independent AI or human reviewer reliably scores nuanced outputs."
---

# Qualify a semantic evaluator

**Inputs.** Frozen rubric, independently labeled cases, candidate reviewer and acceptable error rates. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Isolate the reviewer from writer identity, answer keys, previous grades and unrelated private context. Check whether it helped author the benchmark.
2. Compare decisions with reference labels, separating missed defects, rejected alternatives and unresolved cases. Reverse presentation order where bias is plausible.
3. Stratify errors by consequence. Require untouched examples before qualification. Record limits when labels are sparse or provenance is uncertain.

## Return

Return a qualification verdict limited to the tested scope, confusion counts, disagreements and fallback. Never certify a judge from mock replies.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Agreement on obvious failures masks systematic rejection of legitimate paraphrases. Report error rates by class.

## Sources

Dibia, PDF pp. 271–281 · Gulli & Nawalgaria, PDF pp. 249–250 · [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
