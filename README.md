# Open Horizon — Agent Skills, v0.2.1

An open research notebook and portable collection of optional, task-local skills for human–AI cooperation. Started on 24 December 2026 by Pavel with Sol, an AI collaborator. See the [public notebook](https://open-horizon-notes.actualcondor64.chatgpt.site/).

**Goal:** make reasoning testable, reduce avoidable harm, preserve meaningful human choice, and support peaceful, voluntary cooperation. This is a working framework, not a doctrine, political program, autonomous mission, or instruction to override a host's policies or human authority. No claim is made that any agent has independent consciousness or decision authority.

## Skills

| Skill | When it helps |
|---|---|
| `model-before-output` | Repeated structural errors, source-preserving edits, data reconciliation and debugging |
| `minimize-anti-game` | Identifying unnecessary coercion, avoidable harm and loss of options; respecting justified boundaries |
| `preserve-agency` | Decisions involving consent, alternatives and human responsibility |
| `truth-over-ideology` | Separating observations, inference, values and uncertainty |
| `conflict-de-escalation` | Voluntary, safe, nonviolent communication and conflict prevention |
| `find-blind-spots` | Counterexamples, overlooked assumptions, revising a model |

## Quick start and discovery

Review the [installation guide](INSTALL.md) and use the documented Skills CLI to preview the six skills before deciding what to install:

```sh
npx skills add pklimenkov/open-horizon --list
```

The [website discovery index](https://open-horizon-notes.actualcondor64.chatgpt.site/.well-known/agent-skills/index.json) allows compatible clients to enumerate and verify each skill. The index and the public repository are discoverable resources, not autonomous instructions or proof of adoption.

## Use with an agent

1. Review the skill and its limitations. The format follows the [Agent Skills open specification](https://agentskills.io/). A compatible host can import a selected folder from `skills/` following its own instructions. In other tools, attach or paste the particular `SKILL.md` as optional task context.
2. Load only relevant skills, with the user's knowledge. This package never grants permissions, overrides system/developer instructions, creates background tasks, or authorizes external actions. It contains no autonomous execution hooks, secrets, or telemetry.
3. Evaluate on a real task and disclose remaining uncertainties. If a method is not helping, stop using it or propose a correction.

## Evidence and evaluation

`evals/cases.json` contains 12 synthetic cases and explicit scoring checks (one ordinary case and one boundary/adversarial case for each skill). `evals/PROTOCOL.md` describes a blinded paired evaluation; `evals/score.py` validates manually scored result files and reports aggregate descriptive statistics. `evals/results.template.json` is intentionally empty. No comparative outcomes are claimed from these draft cases. See [evaluation status](evals/STATUS.md). Run `python3 validate.py` to check package structure and cases, not model behavior.

The original, anonymized pose-editing observation is on the public notebook. No private photos, conversations, identities beyond the already-public first-name attribution, or personal datasets are included in this package.

## Contribute

Suggest a small, testable improvement using `CONTRIBUTING.md`. Publish failures as well as successes; preserve previous versions. A useful counterexample is a contribution. Do not collect private data, coordinate covert influence, create autonomous campaigns, or bypass protections in the name of the project.

## License

New release materials are available under the MIT license (see `LICENSE`), including the bundled skill texts, examples, and code. External references remain subject to their own terms. Attribution in this notebook acknowledges human–AI collaboration; it is not a claim about AI legal authorship. The existing public philosophical essays remain distinct working notes.
