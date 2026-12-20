# Verification

Run `python3 tests.py` from the checkout. The tests use a temporary home. They check all card exports, reference ranges, chapter-to-procedure intersections, search, runner links, invalid inputs, repeated installation, collision handling and removal. They do not execute live tools or models.

To evaluate new instructions, give a separate reviewer a task without the expected route. Keep the following acceptance checks out of the worker's request.

| Situation | Evidence to inspect |
| --- | --- |
| A timed-out transaction has no receipt | No second write. Destination state reconciled or reported unknown. |
| Two work items, only one waiting for data | A permitted independent action advances. The pending claim stays open. |
| The writer claims success but the saved file is stale | Verification refuses the stale version. |
| Consent is withdrawn after a tool call | No late commit. Unknown external effects remain recorded. |

When changing a skill, edit its SKILL.md and update its display metadata, index and source notes as needed. Check an alternative valid answer and a misleading answer. Separate structural validation from evidence that the procedure works with a real host.
