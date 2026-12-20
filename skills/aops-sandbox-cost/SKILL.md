---
name: aops-sandbox-cost
description: "Reduce measured startup and idle costs without weakening isolation between agent runs."
---

# Size and retire execution sandboxes

**Inputs.** Per-job start, execution and idle times, billing granularity and isolation requirements. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate time spent provisioning from useful execution and cleanup. Compute cost per verified job including abandoned environments.
2. Compare cold start, trusted prebuilt images and bounded warm reuse. Exclude reuse unless storage, processes, identity and network state are reset verifiably.
3. Check timeout and cancellation cleanup. Reject a faster alternative that leaks prior data, credentials or background activity.

## Return

Return a lifecycle policy, estimated break-even point and evidence needed before changing capacity. No provisioning is authorized.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A warm instance retains a previous job’s working directory. Faster startup cannot justify cross-project exposure.

## Sources

Gulli & Nawalgaria, PDF pp. 176–180 · Dibia, PDF pp. 169–171
