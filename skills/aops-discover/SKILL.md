---
name: aops-discover
description: "Explain what an agent can do here using actual permissions, tools and input constraints."
---

# Show available agent capabilities

**Inputs.** Current role, capability registry and project access. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Resolve advertised operations to working handlers and evaluate their current availability without triggering them.
2. Separate available, setup-dependent and prohibited actions. Give one safe input and expected output for a confusing capability.
3. Recheck after a project switch or revocation. Do not expose private capability details for another tenant.

## Return

Return a short list of available actions, a relevant example and the smallest prerequisite for a requested unavailable action.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A connector is installed but its read grant expired. A global list of tools would advertise a false capability.

## Sources

Dibia, PDF pp. 81–83 · Dibia, PDF pp. 233–235 · Gulli & Nawalgaria, PDF pp. 64–66
