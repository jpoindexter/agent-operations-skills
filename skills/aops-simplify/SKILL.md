---
name: aops-simplify
description: "Determine whether a newer native capability can safely replace custom agent coordination or parsing logic."
---

# Retire obsolete agent scaffolding

**Inputs.** Existing workaround, original failure, alternative path and retained test evidence. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Recover why the workaround existed. Distinguish model limitations from enduring business, access and recovery rules.
2. Compare the simpler path with the current one on original failures, valid alternatives and a changed condition. Measure maintenance surface and operating cost.
3. Remove only the redundant mechanism after verifying observable parity and a reversible return path. Keep deterministic policy checks even when the model usually complies.

## Return

Return a retain or retire recommendation, remaining invariant and rollback trigger. Do not remove protections based on a benchmark alone.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Native structured output can replace text parsing but cannot decide whether a user owns a record.

## Sources

Dibia, PDF pp. 298–300 · Dibia, PDF pp. 380–382 · Gulli & Nawalgaria, PDF pp. 292–295 · Gulli & Nawalgaria, PDF pp. 301–304
