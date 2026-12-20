---
name: aops-privacy
description: "Check a response, log or shared artifact for unnecessary disclosure before release."
---

# Minimize sensitive agent output

**Inputs.** Proposed payload, destination, approved fields and audience. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Inventory visible content plus metadata, links, screenshots, traces and error messages. Exclude fields unrelated to the requested purpose.
2. Prefer omission or scoped aliases. Check whether combinations of remaining fields still reveal a person or protected project.
3. Inspect the actual serialized form and a representative error path. Withhold release if the destination or classification is uncertain.

## Return

Return a field-level redaction plan, retained purpose and unresolved exposure. Never repeat raw sensitive values in the report.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

The response is redacted but the attachment filename contains the customer’s full name.

## Sources

Gulli & Nawalgaria, PDF pp. 201–206 · Dibia, PDF pp. 133–134 · Dibia, PDF pp. 169–170
