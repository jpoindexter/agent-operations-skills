---
name: aops-hooks
description: "Move a recurring agent mistake from reminder text to a deterministic workflow hook."
---

# Enforce a repeatable engineering check

**Inputs.** A documented recurring failure, lifecycle boundary and executable check. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Find the last safe point before the failure becomes costly. Decide whether the check should block, warn or collect evidence.
2. Bind the check to the relevant inputs and change set. Keep it bounded and prevent it from recursively triggering itself.
3. Use one known bad change and a harmless edit. Check timeout behavior and whether an alternate entry point bypasses the intended rule.

## Return

Return a hook specification with triggering event, scope, failure handling and verification evidence. Do not install global hooks without authority.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A post-upload secret scan finds private content only after disclosure. Move the relevant check ahead of transfer.

## Sources

Gulli & Nawalgaria, PDF pp. 137–146 · Gulli & Nawalgaria, PDF pp. 154–159 · Gulli & Nawalgaria, PDF pp. 311–315 · Dibia, PDF pp. 141–144
