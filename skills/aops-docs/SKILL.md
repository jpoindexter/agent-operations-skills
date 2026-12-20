---
name: aops-docs
description: "Update usage instructions and operational notes against a specific verified software change."
---

# Synchronize agent-generated documentation

**Inputs.** Revision, current docs, changed public behavior and test evidence. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Trace one advertised action from documentation to its real entry point. Identify default behavior, prerequisites and changed limitations.
2. Update only affected instructions and examples. Replace obsolete flags and remove private paths, secrets and speculative behavior.
3. Check the documented commands in a safe environment. Label untested examples, changed permissions and migration steps requiring approval.

## Return

Return a documentation patch, verified examples and claims still awaiting execution. Do not change application behavior to make an example pass.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A README documents a command available only on an unreleased branch. Pin it to the correct version or omit it.

## Sources

Gulli & Nawalgaria, PDF pp. 158–160 · Gulli & Nawalgaria, PDF pp. 305–309
