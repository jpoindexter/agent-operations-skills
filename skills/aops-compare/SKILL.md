---
name: aops-compare
description: "Compare two agent designs on equivalent tasks without changing the scoring standard."
---

# Run a paired agent comparison

**Inputs.** Candidate versions, shared input set, scoring protocol and execution limits. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Freeze task conditions and isolate persisted state. Identify what differs and avoid changing the judge at the same time.
2. Use matched cases with balanced ordering. Record outcome, time, interventions, cost, retries and denied actions per case.
3. Report paired wins and losses plus worst regressions. Keep incomplete pairs visible. Distinguish machine measures from measured human effort.

## Return

Return a comparison matrix, sample limitations and adoption decision tied to the original threshold. No new paid run is implied.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

One version gets warmed caches and edited inputs. Its faster result is not a comparable trial.

## Sources

Dibia, PDF pp. 275–282 · Dibia, PDF pp. 285–287 · Gulli & Nawalgaria, PDF pp. 244–251
