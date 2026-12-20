# What changed in the second extraction

A procedure earns a separate route when a caller can supply a specific situation, get a distinct decision or work product back, and tell when the procedure has failed. A product name, an alternate implementation and a renamed step all stay under the original job unless they change that decision.

## Source accounting

| Source | PDF positions processed locally | Numbered chapters | Positions in one or more procedure citations |
| --- | ---: | ---: | ---: |
| Dibia | 400 / 400 | 15 | 332 |
| Gulli and Nawalgaria | 340 / 340 | 22 | 298 |
| Total | 740 / 740 | 37 | 630 |

The last column counts distinct positions within cited ranges. A page may support several jobs. Introductory pages, repeated summaries, indexes and other supporting material need no independent card. The [source notes](sources.md) identify both editions.

Both native extraction and a new local Unlimited OCR pass covered every position. Three four-page batches returned an error or the wrong number of page records. Smaller groups recovered all twelve affected pages. Only the opening blank page in the first file produced no text. Its image-only title page was readable with OCR.

For each page, normalize Unicode, lowercase, split into ASCII letter and number runs, and count the intersection of the native and OCR token multisets. Matching occurrences summed over the files were 197,389 of 198,916 native occurrences (99.23%). This check ignores word order and gives no penalty for extra OCR words. It cannot certify transcription accuracy. Inspecting low-overlap pages found examples of missing chart labels, table contents and split words. The native text supplied those details. OCR also recovered figure labels absent from the embedded text.

## Procedure inventory

| Review | Added | Total | Example distinction |
| --- | ---: | ---: | --- |
| Starting release | 30 | 30 | The original jobs remain addressable. |
| Chapters and operational subsections | 74 | 104 | Choosing a new owner differs from handing over unfinished work. |
| Exercises, appendices and coverage gaps | 13 | 117 | Inspecting one plan differs from grading a completed run. |
| Diagrams, edge conditions and epilogue | 8 | 125 | Choosing a home for a rule differs from enforcing it. |
| Worked examples and secondary checks | 8 | 133 | A deadlock has a waiting chain. A retry loop can be running continuously. |
| Follow-up screen of both text streams and remaining gaps | 0 | 133 | No additional candidate required a separate result and failure check. |

The dispatcher is excluded from all counts. Examples, titles, references and tests are supporting material.

## When to stop

Screen both sources again after additions. Look at unmatched topics, new text from figures, chapter summaries and examples. For each candidate, identify the input, decision, output and failure that distinguish it from the nearest existing route. If the check belongs to an existing job, refine that job. Repeat the sweep when a new job survives.

## Final pass

The final screen searched both text streams for action cues, compared OCR-only vocabulary, mapped the two outlines and checked pages outside the cited ranges. Selected examples of decisions to keep material together follow.

- A diagram about stopping or redirecting a worker adds detail to [interrupt](../skills/aops-interrupt/SKILL.md). A separate diagram-specific skill would make the same decision.
- The exercise comparing history formats belongs in [context-budget](../skills/aops-context-budget/SKILL.md) with the paired design in [compare](../skills/aops-compare/SKILL.md).
- A model benchmark table supplies examples for [provider](../skills/aops-provider/SKILL.md). Its sample prices and scores are unsuitable as current defaults.
- The research summaries in Appendix B support [skill-delta](../skills/aops-skill-delta/SKILL.md), [search-variants](../skills/aops-search-variants/SKILL.md) and [training-data](../skills/aops-training-data/SKILL.md). Naming one job per paper would duplicate the decisions.

Zero additions was the stopping rule for this review. A new task with a genuinely different failure case can still justify another procedure.

## What this measures

The [chapter map](coverage.md) locates source ideas. Page references do not imply that authors prescribed every implementation detail in a card. The [field checks](field-checks.md) cover three routing cases. Automated tests cover the reader, source references, discovery files and reversible installation. No claim is made about autonomous execution, model quality or labor savings.
