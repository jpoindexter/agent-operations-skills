---
name: aops-doc-grounding
description: "Check a generated narrative for unsupported promises, missing qualifications and altered facts."
---

# Trace factual claims to their sources

**Inputs.** Candidate wording, exact approved sources and intended audience. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Split the response into checkable assertions. Extract speaker, scope, condition, quantity, time and modality for each.
2. Locate supporting evidence and relevant exceptions. Classify each assertion as supported, contradicted or unknown. Do not infer a promise from a possibility.
3. Check whether combining true fragments changes their meaning. Recommend the smallest wording change while preserving valid alternatives.

## Return

Return a claim-to-source table and only the corrections justified by evidence. Keep unverifiable statements out of accepted copy.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A source offers replacement only after inspection. The draft promises an immediate replacement using all the same nouns.

## Sources

Gulli & Nawalgaria, PDF pp. 201–206 · Gulli & Nawalgaria, PDF pp. 249–250 · Dibia, PDF pp. 265–275
