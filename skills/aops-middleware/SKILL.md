---
name: aops-middleware
description: "Design interceptors for request validation, execution, result inspection and audit logging."
---

# Order policy checks around tool calls

**Inputs.** Call path, protected resources and denial behavior. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Enumerate every entry point, including retries and direct invocations. Place the same authority check before each effect.
2. Inspect returned content before forwarding it. Record minimal identifiers for failures without leaking payloads. Keep audit failures distinct from execution failures.
3. Test a denied request, tool exception and blocked output. Verify the tool ran zero times on denial and once when only its output was blocked.

## Return

Return the ordered checks, short-circuit behavior, affected entry points and observed call counts.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

The streaming path emits sensitive data before the response filter runs. Buffer or gate chunks before release.

## Sources

Dibia, PDF pp. 122–129 · Dibia, PDF pp. 337–340 · Gulli & Nawalgaria, PDF pp. 204–206
