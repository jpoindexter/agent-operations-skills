---
name: aops-deadlock
description: "Distinguish a circular wait from a valid pause, missing producer or in-flight operation when no task is ready."
---

# Diagnose a blocked workflow at runtime

**Inputs.** One consistent snapshot of pending steps, branch choices, leases, dependencies and external wake conditions. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Remove finished steps and account for running attempts. For every unsatisfied prerequisite identify the producer that can still satisfy it or the event being awaited.
2. Trace the remaining waits. Mark closed cycles with no runnable producer, unreachable producers on skipped branches, and legitimate external waits separately. Confirm ambiguous leases before reassigning work.
3. Refresh the snapshot before intervention. Preserve active operations and blocked approvals. Recommend the smallest dependency correction or explain what will wake the process.

## Return

Return a waiting chain, evidence of whether any step can advance, and a safe next action. Never fabricate a prerequisite or force a completed state.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A required review is waiting on a person and an unrelated pair of steps waits on each other. A single global timeout hides the difference.

## Sources

Dibia, PDF pp. 187–189 · Dibia, PDF pp. 194–195
