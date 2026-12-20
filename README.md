# Agent Operations

A Codex runner and 133 practical procedures for building and operating AI agents. Each procedure also exports as a JSON instruction card for an agent host. No API key, model SDK or background service is required to read the collection.

**Start with a real failure.** An agent submitted an order, lost the confirmation and restarted. Should it try again? Give the runner that context. The recovery procedure asks for destination evidence before a second write. An unavailable receipt leaves the effect unresolved.

## Install for Codex

Use Python 3.9 or later on a system supporting directory symlinks. Keep the checkout in place.

```sh
git clone https://github.com/jpoindexter/agent-operations-skills.git
cd agent-operations-skills
python3 tests.py
python3 install.py --dry-run
python3 install.py
```

Links go into `$CODEX_HOME/skills` or `~/.codex/skills`. Running the installer again is safe. It refuses to overwrite a conflicting entry. To uninstall, run `python3 install.py --remove` from the same checkout before moving it. New Codex sessions can discover the links. The separate [use dispatcher](https://github.com/jpoindexter/use-skill) is optional.

## Run a job

In Codex, call the [runner](skills/agent-ops/SKILL.md) with a goal or name a specialist directly.

```text
$agent-ops Our worker often stalls after a file arrives. Find the first transition that lacks proof.
$aops-prioritize Choose the next authorized action from my backlog. Explain what you would leave waiting.
$aops-verify Check the saved output against the exact sources. Report what cannot be verified.
```

You can also look up a job locally with Python.

```sh
python3 skills/agent-ops/scripts/run.py
python3 skills/agent-ops/scripts/run.py checkpoint
python3 skills/agent-ops/scripts/run.py checkpoint --studio
python3 skills/agent-ops/scripts/run.py --find "event source"
```

The first command lists jobs. The second prints a procedure. The third returns the corresponding JSON card. The fourth searches job names, titles and descriptions using all supplied terms. You can also use a full identifier such as `aops-checkpoint`. A host must explicitly load and enforce instructions. This command never starts a model or executes an action. See [integration notes](notes/host.md).

## Choose a procedure

### Choose work

| Skill | When to use it |
| --- | --- |
| [`$aops-frame`](skills/aops-frame/SKILL.md) | Translate an open business goal into a verifiable agent assignment with a clear stopping point. |
| [`$aops-shape`](skills/aops-shape/SKILL.md) | Decide between deterministic steps, a single decision maker and a coordinated agent team. |
| [`$aops-prioritize`](skills/aops-prioritize/SKILL.md) | Select the next useful action when goals compete, information is missing or one path is blocked. |
| [`$aops-contract`](skills/aops-contract/SKILL.md) | Turn a capability into a narrowly scoped typed tool with verifiable success and failure results. |
| [`$aops-prompt`](skills/aops-prompt/SKILL.md) | Version an agent instruction and separate trusted task constraints from untrusted source data. |
| [`$aops-package`](skills/aops-package/SKILL.md) | Turn a recurring, demonstrated procedure into a discoverable skill and test when it should activate. |

### Act and recover

| Skill | When to use it |
| --- | --- |
| [`$aops-trigger`](skills/aops-trigger/SKILL.md) | Diagnose manual starts, duplicate schedule ticks and UI-dependent recurring execution. |
| [`$aops-checkpoint`](skills/aops-checkpoint/SKILL.md) | Resume a durable workflow after a crash, ambiguous tool response or failed handoff without duplicating side effects. |
| [`$aops-limits`](skills/aops-limits/SKILL.md) | Set time, token, cost, repetition and cancellation limits for a running agent. |
| [`$aops-gate`](skills/aops-gate/SKILL.md) | Defend an agent tool boundary against prompt injection, revoked consent and cross-project actions. |
| [`$aops-handoff`](skills/aops-handoff/SKILL.md) | Delegate bounded work between agents without losing context or creating duplicate owners. |
| [`$aops-parallel`](skills/aops-parallel/SKILL.md) | Decide which tasks can run concurrently and how to reconcile partial results and competing edits. |

### Use evidence and tools

| Skill | When to use it |
| --- | --- |
| [`$aops-context`](skills/aops-context/SKILL.md) | Trim agent context without dropping current constraints, source versions or unresolved work. |
| [`$aops-memory`](skills/aops-memory/SKILL.md) | Manage agent memories and retrieval across projects, corrections and source revocation. |
| [`$aops-research`](skills/aops-research/SKILL.md) | Answer a business question using a collection of unstructured records with traceable evidence and sampling checks. |
| [`$aops-ui-action`](skills/aops-ui-action/SKILL.md) | Design or assess bounded computer-use actions when an approved direct API is unavailable. |
| [`$aops-sandbox`](skills/aops-sandbox/SKILL.md) | Define an isolated workspace for agent-generated commands, scripts and tests. |
| [`$aops-multimodal`](skills/aops-multimodal/SKILL.md) | Handle document images, screenshots or live voice turns with uncertain recognition and interruptions. |

### Design and operate

| Skill | When to use it |
| --- | --- |
| [`$aops-interface`](skills/aops-interface/SKILL.md) | Design an agent experience that makes progress, intervention and genuine completion legible. |
| [`$aops-provider`](skills/aops-provider/SKILL.md) | Assess whether another model or adapter can handle a job within quality, cost and privacy constraints. |
| [`$aops-protocol`](skills/aops-protocol/SKILL.md) | Decide whether an agent needs a local function, a tool interface, a remote collaborator or a separate transaction boundary. |
| [`$aops-platform`](skills/aops-platform/SKILL.md) | Compare a small existing agent engine against framework adoption, managed execution or a self-hosted worker. |
| [`$aops-trace`](skills/aops-trace/SKILL.md) | Diagnose where an objective stalled or an apparent success lost its evidence. |
| [`$aops-liveness`](skills/aops-liveness/SKILL.md) | Detect stuck workers and shut down safely without competing owners or repeated work. |

### Verify and improve

| Skill | When to use it |
| --- | --- |
| [`$aops-evaluate`](skills/aops-evaluate/SKILL.md) | Build task-level evaluation cases that distinguish real outcomes, compliant alternatives and convincing false passes. |
| [`$aops-verify`](skills/aops-verify/SKILL.md) | Audit one claimed completion against its saved artifact, evidence and permitted effects. |
| [`$aops-repair`](skills/aops-repair/SKILL.md) | Design a bounded correction after an independent check rejects a candidate. |
| [`$aops-optimize`](skills/aops-optimize/SKILL.md) | Improve measured throughput, cost or latency while preserving outcomes and permissions. |
| [`$aops-learn`](skills/aops-learn/SKILL.md) | Turn recurring failures into a versioned skill change with promotion and rollback criteria. |
| [`$aops-software`](skills/aops-software/SKILL.md) | Scope a software engineering agent from issue reproduction through an independently checked local patch. |

### Decide and coordinate

| Skill | When to use it |
| --- | --- |
| [`$aops-fit`](skills/aops-fit/SKILL.md) | Screen a recurring request for automation before investing in an agent. |
| [`$aops-decompose`](skills/aops-decompose/SKILL.md) | Convert an approved outcome into a dependency map of independently verifiable pieces. |
| [`$aops-routine`](skills/aops-routine/SKILL.md) | Replace model discretion with a bounded sequence when the order and allowed exceptions are known. |
| [`$aops-route`](skills/aops-route/SKILL.md) | Choose a responsible worker for ambiguous intake using capability and scope evidence. |
| [`$aops-group-turn`](skills/aops-group-turn/SKILL.md) | Control speaker selection and completion in a collaborative multi-agent thread. |
| [`$aops-debate`](skills/aops-debate/SKILL.md) | Adjudicate disagreement between specialists who propose incompatible answers. |
| [`$aops-delegate-tool`](skills/aops-delegate-tool/SKILL.md) | Ask for narrow expertise while keeping the parent agent responsible for the decision. |
| [`$aops-progress`](skills/aops-progress/SKILL.md) | Detect stalled reasoning after an agent step and choose continuation, replanning or a stop. |
| [`$aops-termination`](skills/aops-termination/SKILL.md) | Specify precedence among task success, stop requests, budget limits and no-progress detection. |

### Make control visible

| Skill | When to use it |
| --- | --- |
| [`$aops-discover`](skills/aops-discover/SKILL.md) | Explain what an agent can do here using actual permissions, tools and input constraints. |
| [`$aops-approval`](skills/aops-approval/SKILL.md) | Bundle a bounded decision for human approval and invalidate consent when the proposed effect changes. |
| [`$aops-interrupt`](skills/aops-interrupt/SKILL.md) | Process a correction, cancellation or reassignment while a worker is still running. |
| [`$aops-async-review`](skills/aops-async-review/SKILL.md) | Adapt an interactive job to run while the owner is away without making hidden decisions. |
| [`$aops-events`](skills/aops-events/SKILL.md) | Define the contract between a running agent and an interface that must reconnect or receive controls. |
| [`$aops-autonomy`](skills/aops-autonomy/SKILL.md) | Decide which parts of an agent job can run unattended and which require explicit approval. |

### Engineer tools and instructions

| Skill | When to use it |
| --- | --- |
| [`$aops-tool-loop`](skills/aops-tool-loop/SKILL.md) | Wire a model response to a tool result and back to the same conversation. |
| [`$aops-schema`](skills/aops-schema/SKILL.md) | Reject malformed or internally inconsistent machine-readable responses before routing work. |
| [`$aops-tool-surface`](skills/aops-tool-surface/SKILL.md) | Redesign a confusing or excessively powerful set of agent tools around real tasks. |
| [`$aops-middleware`](skills/aops-middleware/SKILL.md) | Design interceptors for request validation, execution, result inspection and audit logging. |
| [`$aops-retry`](skills/aops-retry/SKILL.md) | Choose between retry, repair, reconciliation and escalation after a tool failure. |
| [`$aops-examples`](skills/aops-examples/SKILL.md) | Select compact examples that teach a decision boundary without leaking test answers. |
| [`$aops-prompt-regression`](skills/aops-prompt-regression/SKILL.md) | Determine whether an instruction edit improved behavior across a fixed evaluation set. |
| [`$aops-skill-loader`](skills/aops-skill-loader/SKILL.md) | Build or audit a registry that discovers skills without executing untrusted instructions at startup. |
| [`$aops-hooks`](skills/aops-hooks/SKILL.md) | Move a recurring agent mistake from reminder text to a deterministic workflow hook. |

### Protect data and knowledge

| Skill | When to use it |
| --- | --- |
| [`$aops-scratchpad`](skills/aops-scratchpad/SKILL.md) | Keep short-lived working state separate from permanent company memory across sessions. |
| [`$aops-chunk`](skills/aops-chunk/SKILL.md) | Split source documents into retrievable units while keeping context and citation anchors intact. |
| [`$aops-retrieve`](skills/aops-retrieve/SKILL.md) | Improve retrieval when plausible results omit the precise supporting passage. |
| [`$aops-research-loop`](skills/aops-research-loop/SKILL.md) | Decide whether another search can resolve a specific unanswered question within an approved corpus. |
| [`$aops-relations`](skills/aops-relations/SKILL.md) | Handle multi-hop questions where similarity search alone can confuse connected entities. |
| [`$aops-memory-write`](skills/aops-memory-write/SKILL.md) | Decide whether an observation should create, revise, expire or leave unchanged a durable fact. |
| [`$aops-injection`](skills/aops-injection/SKILL.md) | Trace instructions embedded in retrieved content and prevent them from becoming tool authority. |
| [`$aops-privacy`](skills/aops-privacy/SKILL.md) | Check a response, log or shared artifact for unnecessary disclosure before release. |
| [`$aops-identity`](skills/aops-identity/SKILL.md) | Prevent an agent or delegated worker from acting with the wrong principal or tenant authority. |

### Connect systems

| Skill | When to use it |
| --- | --- |
| [`$aops-mcp`](skills/aops-mcp/SKILL.md) | Define the contract and lifecycle of a model context protocol client and server connection. |
| [`$aops-remote-task`](skills/aops-remote-task/SKILL.md) | Track a long-running delegated task across lost connections and out-of-order agent updates. |
| [`$aops-declarative-ui`](skills/aops-declarative-ui/SKILL.md) | Translate a declarative component request into a trusted native UI action. |
| [`$aops-purchase`](skills/aops-purchase/SKILL.md) | Audit the difference between shopping intent, a concrete order and permission to pay. |
| [`$aops-adapter`](skills/aops-adapter/SKILL.md) | Verify that a provider switch preserves message, tool and error semantics. |
| [`$aops-workflow-graph`](skills/aops-workflow-graph/SKILL.md) | Find unreachable jobs, invalid transitions and unsafe joins before running a workflow. |
| [`$aops-workflow-version`](skills/aops-workflow-version/SKILL.md) | Resume saved work after workflow code or state definitions change. |
| [`$aops-worker-scale`](skills/aops-worker-scale/SKILL.md) | Determine when to add workers and what state must leave an individual process first. |

### Operate durable workloads

| Skill | When to use it |
| --- | --- |
| [`$aops-wake`](skills/aops-wake/SKILL.md) | Design how a recurring worker learns that something changed without unnecessary model calls. |
| [`$aops-intake`](skills/aops-intake/SKILL.md) | Process file or webhook arrivals without losing, duplicating or misrouting records. |
| [`$aops-idempotency`](skills/aops-idempotency/SKILL.md) | Prevent repeated deliveries or concurrent attempts from applying one business effect twice. |
| [`$aops-shutdown`](skills/aops-shutdown/SKILL.md) | Plan a graceful stop during queued or in-flight agent operations. |
| [`$aops-async-api`](skills/aops-async-api/SKILL.md) | Design a request and status API for work that outlives a client connection. |
| [`$aops-spend`](skills/aops-spend/SKILL.md) | Compute observed cost, outstanding exposure and safe remaining capacity across related workers. |
| [`$aops-runtime-boundary`](skills/aops-runtime-boundary/SKILL.md) | Find effects that bypass external policy checks in an agent harness. |

### Work with real interfaces

| Skill | When to use it |
| --- | --- |
| [`$aops-ground`](skills/aops-ground/SKILL.md) | Choose an accessibility tree, document structure or visual observation to identify a UI control reliably. |
| [`$aops-session`](skills/aops-session/SKILL.md) | Prevent browser or desktop automation from leaking session state across users and jobs. |
| [`$aops-voice-turn`](skills/aops-voice-turn/SKILL.md) | Design a real-time voice turn boundary when the speaker interrupts or corrects the agent. |
| [`$aops-voice-latency`](skills/aops-voice-latency/SKILL.md) | Locate delay between end of speech and first audible response in a voice system. |
| [`$aops-media-route`](skills/aops-media-route/SKILL.md) | Route mixed text, images and audio to the least invasive adequate representation. |

### Measure outcomes

| Skill | When to use it |
| --- | --- |
| [`$aops-extract-answer`](skills/aops-extract-answer/SKILL.md) | Find the authoritative answer in a transcript with tool results, drafts and multiple speakers. |
| [`$aops-rubric`](skills/aops-rubric/SKILL.md) | Translate tacit reviewer criteria into repeatable grading rules for varied legitimate outputs. |
| [`$aops-judge`](skills/aops-judge/SKILL.md) | Check whether an independent AI or human reviewer reliably scores nuanced outputs. |
| [`$aops-holdout`](skills/aops-holdout/SKILL.md) | Detect benchmark contamination and prevent test cases from becoming prompt examples or training material. |
| [`$aops-trajectory`](skills/aops-trajectory/SKILL.md) | Detect excess work, forbidden actions and lucky success hidden behind a correct final answer. |
| [`$aops-compare`](skills/aops-compare/SKILL.md) | Compare two agent designs on equivalent tasks without changing the scoring standard. |
| [`$aops-test-gaps`](skills/aops-test-gaps/SKILL.md) | Audit coverage of agent branches that line coverage and happy-path tests can miss. |
| [`$aops-red-team`](skills/aops-red-team/SKILL.md) | Design harmless adversarial evaluation cases for an owned agent using isolated fixtures. |
| [`$aops-rollout`](skills/aops-rollout/SKILL.md) | Evaluate agent rollout readiness against unresolved risk, ownership and recovery evidence. |

### Learn from failures

| Skill | When to use it |
| --- | --- |
| [`$aops-diagnose`](skills/aops-diagnose/SKILL.md) | Determine whether a failure belongs to context, tooling, orchestration, evaluation or the model. |
| [`$aops-stall`](skills/aops-stall/SKILL.md) | Recognize a stalled correction loop despite changing logs or rewritten responses. |
| [`$aops-lessons`](skills/aops-lessons/SKILL.md) | Capture an incident as a narrow repeatable check before changing shared procedures. |
| [`$aops-skill-delta`](skills/aops-skill-delta/SKILL.md) | Edit a single failing skill while preserving successful behaviors and routing boundaries. |
| [`$aops-search-variants`](skills/aops-search-variants/SKILL.md) | Explore alternative implementations only when a reliable, bounded evaluator exists. |
| [`$aops-training-data`](skills/aops-training-data/SKILL.md) | Assess whether production traces can inform skill or model improvement without contaminating tests or exposing private content. |
| [`$aops-approval-load`](skills/aops-approval-load/SKILL.md) | Identify repeated approval requests that consume owner time without improving safety. |

### Extract business evidence

| Skill | When to use it |
| --- | --- |
| [`$aops-cache`](skills/aops-cache/SKILL.md) | Avoid repeated fetches while preserving source freshness and access controls. |
| [`$aops-prefilter`](skills/aops-prefilter/SKILL.md) | Audit a keyword or rule filter before using it to reduce expensive document analysis. |
| [`$aops-classify`](skills/aops-classify/SKILL.md) | Turn messy records into consistent categories and auditable extracted fields. |
| [`$aops-trends`](skills/aops-trends/SKILL.md) | Check whether an apparent change across periods or groups survives denominator and source checks. |
| [`$aops-responsibility`](skills/aops-responsibility/SKILL.md) | Identify harms and accountability gaps created by many individually permitted actions. |

### Commission and review work

| Skill | When to use it |
| --- | --- |
| [`$aops-value`](skills/aops-value/SKILL.md) | Determine whether an agent reduces owner effort or simply moves work into setup and review. |
| [`$aops-critic`](skills/aops-critic/SKILL.md) | Review a draft against a fixed brief and send actionable defects back to its author. |
| [`$aops-framework`](skills/aops-framework/SKILL.md) | Evaluate whether adopting a framework closes a verified engineering gap in an existing agent system. |
| [`$aops-spec`](skills/aops-spec/SKILL.md) | Turn an engineering request into a small implementation brief with a falsifiable result and review boundaries. |
| [`$aops-code-review`](skills/aops-code-review/SKILL.md) | Find material defects in a proposed diff without letting the author grade its own solution. |
| [`$aops-docs`](skills/aops-docs/SKILL.md) | Update usage instructions and operational notes against a specific verified software change. |

### Control execution quality

| Skill | When to use it |
| --- | --- |
| [`$aops-effort`](skills/aops-effort/SKILL.md) | Choose when additional model reasoning is worth its delay and cost within an approved route. |
| [`$aops-plan-check`](skills/aops-plan-check/SKILL.md) | Check a proposed sequence of actions against actual capabilities, prerequisites and limits before dispatch. |
| [`$aops-context-budget`](skills/aops-context-budget/SKILL.md) | Budget an agent request when tool traces, long documents or repeated instructions exceed available context. |
| [`$aops-doc-grounding`](skills/aops-doc-grounding/SKILL.md) | Check a generated narrative for unsupported promises, missing qualifications and altered facts. |
| [`$aops-cascade`](skills/aops-cascade/SKILL.md) | Prevent a failing agent or service from exhausting shared capacity or contaminating downstream work. |
| [`$aops-fanout-review`](skills/aops-fanout-review/SKILL.md) | Integrate parallel review findings into a single actionable defect list without losing minority concerns. |
| [`$aops-evaluation-backlog`](skills/aops-evaluation-backlog/SKILL.md) | Decide which agent failures should change the roadmap and which belong in test maintenance. |

### Refine the operating system

| Skill | When to use it |
| --- | --- |
| [`$aops-instruction-home`](skills/aops-instruction-home/SKILL.md) | Decide whether a recurring instruction belongs in project rules, a workflow, a skill or an enforced check. |
| [`$aops-instrument`](skills/aops-instrument/SKILL.md) | Design low-disclosure telemetry that connects tool attempts, worker calls and final outcomes. |
| [`$aops-simplify`](skills/aops-simplify/SKILL.md) | Determine whether a newer native capability can safely replace custom agent coordination or parsing logic. |
| [`$aops-supervisor`](skills/aops-supervisor/SKILL.md) | Specify watchdog behavior for a crashed, intentionally stopped or repeatedly failing worker process. |
| [`$aops-state-merge`](skills/aops-state-merge/SKILL.md) | Resolve conflicting writes to shared agent state without losing facts or silently overwriting owner edits. |
| [`$aops-sandbox-cost`](skills/aops-sandbox-cost/SKILL.md) | Reduce measured startup and idle costs without weakening isolation between agent runs. |
| [`$aops-headless`](skills/aops-headless/SKILL.md) | Check whether a previously interactive task can run without a terminal, desktop prompts or hidden session state. |
| [`$aops-promotion`](skills/aops-promotion/SKILL.md) | Decide whether an agent failure needs a prompt edit, a tool change, a runtime guard or model-level learning. |

### Qualify model and runtime decisions

| Skill | When to use it |
| --- | --- |
| [`$aops-persona`](skills/aops-persona/SKILL.md) | Test whether an assigned persona changes uncertainty, unsupported guesses or willingness to escalate. |
| [`$aops-input-scope`](skills/aops-input-scope/SKILL.md) | Decide which parts of an incoming user request an agent may handle before retrieval or dispatch. |
| [`$aops-model-escalation`](skills/aops-model-escalation/SKILL.md) | Design a quality-triggered second model attempt for a read-only task under an existing authorization. |
| [`$aops-tuning-decision`](skills/aops-tuning-decision/SKILL.md) | Distinguish a residual model limitation from a fixable workflow defect before proposing a training project. |
| [`$aops-state-store`](skills/aops-state-store/SKILL.md) | Check that saved step position, state and ownership survive a process change as a coherent unit. |
| [`$aops-service-package`](skills/aops-service-package/SKILL.md) | Qualify the reproducibility of an agent service package across its API, worker and state dependencies. |

### Diagnose waiting and recall

| Skill | When to use it |
| --- | --- |
| [`$aops-deadlock`](skills/aops-deadlock/SKILL.md) | Distinguish a circular wait from a valid pause, missing producer or in-flight operation when no task is ready. |
| [`$aops-memory-rank`](skills/aops-memory-rank/SKILL.md) | Decide how relevance, age and frequency should affect recall among already eligible memories. |

## Provenance and checks

- [Source notes and limitations](notes/sources.md)
- [Chapter coverage](notes/coverage.md)
- [Extraction audit](notes/extraction-audit.md)
- [Routing examples and field checks](notes/field-checks.md)
- [Worked example with a blocked task](notes/example.md)
- [Verification and contribution guide](notes/testing.md)
- [Release history](CHANGELOG.md)

These are original procedures informed by the cited books and guides. The repository excludes source books, extracted text and figures. The authors and publishers have no affiliation with this project.
