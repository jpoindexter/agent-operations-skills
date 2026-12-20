---
name: aops-retrieve
description: "Improve retrieval when plausible results omit the precise supporting passage."
---

# Diagnose search and reranking failures

**Inputs.** Query set, approved index, known relevant passages and context limit. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Check corpus coverage and permissions first. Compare exact lookup for identifiers with semantic retrieval for paraphrases.
2. Measure whether the target entered the candidate pool and whether reranking retained it in the final window. Deduplicate repeated sources.
3. Inspect failures separately for indexing, recall, ranking and generation. Do not tune a prompt to compensate for an absent source.

## Return

Return the earliest missing stage, evidence ranks and one controlled change to test on untouched queries.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A correct passage ranks third but a two-item context excludes it. Rebuilding the whole index may be unnecessary.

## Sources

Gulli & Nawalgaria, PDF pp. 169–172 · Dibia, PDF pp. 111–115
