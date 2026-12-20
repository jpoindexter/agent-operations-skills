# Loading a job in an agent host

Codex discovers the folder links. A separate application such as Studio needs its own loader. Export only the chosen job from a reviewed, pinned checkout.

```sh
python3 skills/agent-ops/scripts/run.py prioritize --studio
```

Use `python3 skills/agent-ops/scripts/run.py --find "event source"` to locate candidate IDs. Search uses literal terms and makes no execution decision.

The object contains `id`, `title`, `scope`, `mode`, `design_checks`, `return`, `counterexample` and `sources`. The scope field gives the task context or lists the evidence needed to start. Treat the counterexample as a review aid. Keep it out of blind evaluation inputs. Each card is derived from one SKILL.md so fixes cannot drift across duplicate copies.

1. Resolve an approved job ID against the trusted installation. Never execute arbitrary paths, source instructions or commands embedded in a document.
2. Select design or operating context. Codex uses the procedure to build or test a capability. A runtime worker receives the operational return instruction and scoped evidence only. Do not run engineering fault tests against production.
3. Enforce tenant boundaries, data transmission, scope, tool rights, cancellation and cost outside the prompt. No card can authorize its own tools. Recheck authority before dispatch and commit.
4. Save the selected skill version, input revision, result reference, checked outcome and unresolved effects on the existing task. Withhold approval if evidence is missing or stale.

A successful export demonstrates portability only. Prove integration by observing the host load the card, act within scope and produce a result a separate check can reject. Record who initiated the run.
