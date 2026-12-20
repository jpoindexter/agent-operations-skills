---
name: aops-test-gaps
description: "Audit coverage of agent branches that line coverage and happy-path tests can miss."
---

# Find missing behavioral tests

**Inputs.** Requirements, current tests, recent failures and state transitions. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Map risky transitions to existing assertions and identify which tests merely reach code. Include returns after interruption and denial.
2. Choose the smallest failing variation for an uncovered transition. Specify an observable outcome and any effects that must remain absent.
3. In an authorized isolated environment, verify a known fault would fail the check. Separate unexercised cases from passed cases.

## Return

Return a transition-to-test map, highest-risk omission and exact check needed. Do not weaken existing assertions to improve a score.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

The denial branch executes in tests but no assertion checks that the tool was never called.

## Sources

Gulli & Nawalgaria, PDF pp. 151–157 · Dibia, PDF pp. 267–272
