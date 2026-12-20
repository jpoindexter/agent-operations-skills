---
name: aops-training-data
description: "Assess whether production traces can inform skill or model improvement without contaminating tests or exposing private content."
---

# Screen traces for safe learning

**Inputs.** Provenance, collection terms, permitted reuse, labels and retained evaluation sets. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate operational diagnostics from records explicitly approved for learning. Exclude uncertain rights, private payloads, untrusted instructions and grading keys.
2. Deduplicate related trajectories and flag outcomes with weak or circular labels. Record revocation and deletion dependencies.
3. Compare selected and excluded groups for bias and missing failures. Preserve clean evaluation partitions before experimentation.

## Return

Return inclusion rules, counts by exclusion reason and evidence still needed. Do not upload, train or repurpose data from access alone.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A successful tool call came from an unauthorized action. Success is not a valid positive label for that trace.

## Sources

Gulli & Nawalgaria, PDF pp. 331–337 · Dibia, PDF pp. 134–135 · Dibia, PDF pp. 283–284
