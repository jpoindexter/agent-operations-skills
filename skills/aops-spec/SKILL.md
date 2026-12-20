---
name: aops-spec
description: "Turn an engineering request into a small implementation brief with a falsifiable result and review boundaries."
---

# Write a contract for a coding agent

**Inputs.** Issue, current behavior, allowed files and acceptance owner. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Describe the starting state, user action and observable difference. Record prohibited changes and interfaces that must remain compatible.
2. Define a failure reproduction, one edge case and verification commands grounded in the actual project. Separate test fixtures from live acceptance.
3. Give the implementer freedom over reversible details. Identify where missing authority or a design tradeoff must stop execution.

## Return

Return a concise work order with scope, constraints, evidence and handback conditions. Leave code unchanged when only a specification was requested.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A request to improve search becomes a prescribed database rewrite before anyone identifies the failing query.

## Sources

Gulli & Nawalgaria, PDF pp. 133–137 · Gulli & Nawalgaria, PDF pp. 145–155 · Gulli & Nawalgaria, PDF pp. 158–160 · Dibia, PDF pp. 370–372
