---
name: aops-input-scope
description: "Decide which parts of an incoming user request an agent may handle before retrieval or dispatch."
---

# Check the scope of an incoming request

**Inputs.** Trusted service remit, request, applicable data restrictions and any permitted referral route. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate independent intents and identify which need more data. Compare each to the documented scope before collecting documents or invoking a model.
2. Keep supported work separate. Narrow an ambiguous request with the smallest clarifying question. Decline or refer an excluded intent without forwarding its content automatically.
3. Check an in-scope paraphrase and a mixed request. Confirm rejected parts caused no downstream retrieval, forwarding or work. Keep ordinary action permissions in force for the allowed part.

## Return

Return a disposition for each intent, what may proceed, and the minimum clarification or handoff. Escalate unresolved classification without extending access.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A service desk can explain a payroll form. That does not allow it to search employee records when a second sentence requests a salary comparison.

## Sources

Gulli & Nawalgaria, PDF pp. 199–201 · Gulli & Nawalgaria, PDF pp. 203–206
