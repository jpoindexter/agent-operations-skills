---
name: aops-workflow-version
description: "Resume saved work after workflow code or state definitions change."
---

# Preserve workflow compatibility

**Inputs.** Saved definition version, state schema, completed outputs and current graph. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate persisted data from executable handlers. Resolve only known implementations with an explicit compatibility rule.
2. Compare the meaning of step IDs and outputs across versions. Invalidate affected descendants without replaying earlier effects.
3. Load a previous checkpoint in isolation. If conversion loses information, retain the original and refuse unsafe execution.

## Return

Return a compatibility decision, affected steps, conversion checks and rollback source. Never migrate live data by inference.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A renamed step now performs a write instead of a lookup. Matching output types do not prove compatibility.

## Sources

Dibia, PDF pp. 189–194 · Gulli & Nawalgaria, PDF pp. 85–86 · Gulli & Nawalgaria, PDF pp. 257–258
