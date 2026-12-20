---
name: aops-search-variants
description: "Explore alternative implementations only when a reliable, bounded evaluator exists."
---

# Evaluate competing solution variants

**Inputs.** Seed solution, executable evaluator, resource budget and constraints. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Freeze correctness and safety checks before defining a performance objective. Keep a baseline and private examples outside variant generation.
2. Vary one relevant behavior at a time in isolation. Reject invalid candidates before ranking valid ones and retain distinct promising alternatives.
3. Recheck finalists against untouched cases. Stop at the agreed cost or no-improvement limit and preserve the incumbent if gains disappear.

## Return

Return a candidate ledger, rejected variants with causes and a reproducible winning comparison. No unapproved execution or promotion.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A faster implementation skips expensive inputs. Correctness gates must run before speed ranking.

## Sources

Gulli & Nawalgaria, PDF pp. 323–330 · Gulli & Nawalgaria, PDF pp. 264–267
