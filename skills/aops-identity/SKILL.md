---
name: aops-identity
description: "Prevent an agent or delegated worker from acting with the wrong principal or tenant authority."
---

# Scope a service identity

**Inputs.** User, service principal, tenant, delegated operation and grant lifetime. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Trace whose authority each hop uses. Compare the requester’s rights with the service’s available privileges.
2. Constrain each call to the intersection of actor, resource and operation scopes. Bind delegated work to an expiry and revocation path.
3. Check a cross-tenant request, removed membership and a late callback. Keep credential values out of the evidence.

## Return

Return a principal-to-action matrix, overbroad edges and required denial behavior. Do not rotate or provision credentials.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A service account can read all workspaces. That does not make every caller a workspace administrator.

## Sources

Gulli & Nawalgaria, PDF pp. 207–209 · Dibia, PDF pp. 319–322
