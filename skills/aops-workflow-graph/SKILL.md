---
name: aops-workflow-graph
description: "Find unreachable jobs, invalid transitions and unsafe joins before running a workflow."
---

# Validate a workflow graph

**Inputs.** Step contracts, dependency edges and branch conditions. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. List producers and consumers for each required input. Check type compatibility, missing nodes, duplicate identities and unreachable outcomes.
2. Walk every branch including invalid input. Separate mutually exclusive branches from parallel prerequisites and require an exit for cycles.
3. Trace one minimal success and one failed dependency. Confirm the graph can terminate without waiting for a branch it never activated.

## Return

Return a corrected edge list, invalid paths and counterexample route. Preserve the existing executor.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

An all-branches join waits forever after a mutually exclusive choice. Depend on the selected path only.

## Sources

Dibia, PDF pp. 174–189 · Gulli & Nawalgaria, PDF pp. 80–85
