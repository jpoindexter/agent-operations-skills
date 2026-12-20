---
name: aops-skill-loader
description: "Build or audit a registry that discovers skills without executing untrusted instructions at startup."
---

# Load agent skills on demand

**Inputs.** Trusted roots, manifests, capability policy and installed versions. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Index stable identifiers and trigger descriptions first. Reject conflicting identities and paths escaping the approved root.
2. Resolve the selected version before loading its instructions. Treat scripts as separate executable capabilities requiring host checks.
3. Test a cold install, duplicate name, missing resource and changed manifest. Verify the selected content matches the advertised version.

## Return

Return the registry decision, loaded version and rejected resources. Never execute referenced code as part of discovery.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Two folders publish the same skill name with different scripts. Directory order must not decide which code runs.

## Sources

Gulli & Nawalgaria, PDF pp. 64–65 · Gulli & Nawalgaria, PDF pp. 119–125 · Gulli & Nawalgaria, PDF pp. 129–131
