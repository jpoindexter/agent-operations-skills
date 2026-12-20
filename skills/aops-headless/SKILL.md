---
name: aops-headless
description: "Check whether a previously interactive task can run without a terminal, desktop prompts or hidden session state."
---

# Qualify a noninteractive agent entry point

**Inputs.** Invocation contract, required state, exact input, result destination and execution scope. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Identify interactive defaults, inherited credentials, terminal reads and relative paths. Replace only those with approved explicit inputs.
2. Define separate machine output, diagnostics and exit states for success, blocked, failed and interrupted work. Never interpret a prompt timeout as consent.
3. Exercise from an isolated working directory with no standard input. Reopen the result and verify that missing authority exits safely rather than waiting forever.

## Return

Return the headless contract, dependencies and observed behavior. Distinguish a manual command from a scheduled start.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A script works in a developer shell only because a previous login populated an environment variable. A background worker may lack it.

## Sources

Gulli & Nawalgaria, PDF pp. 142–146 · Gulli & Nawalgaria, PDF pp. 220–228 · Dibia, PDF pp. 88–90
