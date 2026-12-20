---
name: aops-relations
description: "Handle multi-hop questions where similarity search alone can confuse connected entities."
---

# Choose and verify relationship evidence

**Inputs.** Entities, relationship question, accessible sources and relevant dates. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Translate the question into edges with direction and time. Resolve ambiguous identities before linking records.
2. Compare direct lookup, structured joins and graph traversal against a small set of known paths. Filter permissions at every edge.
3. Cite support for each hop. Stop at broken or inaccessible links and avoid asserting the endpoint from proximity alone.

## Return

Return the supported path, missing edge and simplest representation sufficient for the queries.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Two people share a name and a project. An inferred reporting line needs a separate source.

## Sources

Gulli & Nawalgaria, PDF pp. 172–174 · Dibia, PDF pp. 111–114
