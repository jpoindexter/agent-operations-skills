---
name: aops-skill-delta
description: "Edit a single failing skill while preserving successful behaviors and routing boundaries."
---

# Revise one skill from feedback

**Inputs.** Existing skill version, failed cases, successful neighbors and deployment scope. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Identify the smallest wrong instruction, missing prerequisite or discovery error. Check whether the runtime can actually do the job.
2. Propose a minimal edit and retain a diff. Do not expand tool rights, replace independent evaluation data or rewrite unrelated sections.
3. Compare held-out gains, new false activations and lost successes. Keep the prior version if the benefit is ambiguous.

## Return

Return a proposed versioned edit, paired evidence and rollback instructions. Do not promote the edit automatically.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A new trigger fixes one request but steals unrelated work from adjacent skills. Include routing regressions.

## Sources

Gulli & Nawalgaria, PDF pp. 125–130 · Gulli & Nawalgaria, PDF pp. 317–323 · Gulli & Nawalgaria, PDF pp. 333–336
