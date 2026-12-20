---
name: aops-service-package
description: "Qualify the reproducibility of an agent service package across its API, worker and state dependencies."
---

# Check an agent service package

**Inputs.** Build manifest, reviewed revision, service entry points, dependency versions and permitted local checks. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Trace each runtime role to its built artifact. Identify undeclared host tools, floating dependencies, bundled credentials and writable state inside disposable layers.
2. Map startup readiness, durable storage and shutdown for each required dependency. Verify the API and worker agree on task format and the running artifact version.
3. In an approved isolated environment check clean startup and a worker replacement using only declared resources. Inspect destination state before reporting recovery. Record missing runtime proof explicitly.

## Return

Return a package manifest, version evidence, readiness checks and release blockers. Do not deploy or publish as part of this review.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A developer machine launches with an untracked helper on its search path. The packaged worker fails while the API still reports healthy.

## Sources

Dibia, PDF pp. 241–244 · Gulli & Nawalgaria, PDF pp. 259–261
