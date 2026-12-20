---
name: aops-prefilter
description: "Audit a keyword or rule filter before using it to reduce expensive document analysis."
---

# Measure what a cheap filter misses

**Inputs.** Corpus, proposed filter, review sample, unit of counting and cost estimate. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Fix the unit of analysis first. Message recall cannot establish customer coverage without grouping by customer. Count retained and rejected records by source group. Sample both groups, including cases with vocabulary absent from the rule.
2. Independently label the sample. Estimate missed positives using group sizes and flag small samples. Compare saved work with the consequence of omissions.
3. Tune on a development partition and recheck on an untouched subset. Keep an audit path for excluded records.

## Return

Return the selection funnel, estimated misses, uncertainty and whether the savings justify the loss. Do not claim recall from retained records alone.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Every selected record is relevant, but half of the truly relevant records use different vocabulary. Precision hides the failure.

## Sources

Dibia, PDF pp. 350–354 · Dibia, PDF pp. 359–363 · Gulli & Nawalgaria, PDF pp. 193–195
