---
name: aops-worker-scale
description: "Determine when to add workers and what state must leave an individual process first."
---

# Set a worker scaling threshold

**Inputs.** Queue wait, utilization, service time, rate limits and current storage topology. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Find the saturated dependency. Distinguish slow provider responses, local contention and expensive startup.
2. Calculate required concurrency for the observed arrival rate and service time. Cap it by downstream limits and the cost allowance.
3. Before adding workers, verify shared progress, exclusive claims and recovery on owner loss. Keep a single worker when the bottleneck lies elsewhere.

## Return

Return a measured scaling threshold, limiting resource and rollback condition. Do not provision capacity.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A provider already rejects calls for quota exhaustion. More workers increase retries rather than throughput.

## Sources

Dibia, PDF pp. 193–194 · Dibia, PDF pp. 241–244 · Dibia, PDF pp. 250–252 · Gulli & Nawalgaria, PDF pp. 232–241
