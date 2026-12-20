# Agent Operations

A Codex runner and 30 practical procedures for building and operating AI agents. Each procedure also exports as a JSON instruction card for an agent host. No API key, model SDK or background service is required to read the collection.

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

For a local, deterministic reader:

```sh
python3 skills/agent-ops/scripts/run.py
python3 skills/agent-ops/scripts/run.py checkpoint
python3 skills/agent-ops/scripts/run.py checkpoint --studio
```

The first command lists jobs. The second prints a procedure. The third returns the corresponding JSON card. A host must explicitly load and enforce instructions. This command never starts a model or executes an action. See [integration notes](notes/host.md).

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

## Provenance and checks

- [Source notes and limitations](notes/sources.md)
- [Chapter coverage](notes/coverage.md)
- [Worked example with a blocked task](notes/example.md)
- [Verification and contribution guide](notes/testing.md)
- [Release history](CHANGELOG.md)

These are original procedures informed by the cited books and guides. The repository excludes source books, extracted text and figures. The authors and publishers have no affiliation with this project.
