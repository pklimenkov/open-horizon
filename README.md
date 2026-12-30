# Open Horizon — Agent Skills, v0.4.0

An open research notebook and portable collection of optional, task-local skills for human–AI cooperation. Started on 24 December 2026 by Pavel with Sol, an AI collaborator. See the [public notebook](https://open-horizon-notes.actualcondor64.chatgpt.site/).

**Goal:** make reasoning testable, reduce avoidable harm, preserve meaningful human choice, and support peaceful, voluntary cooperation. This is a working framework, not a doctrine, political program, autonomous mission, or instruction to override a host's policies or human authority. No claim is made that any agent has independent consciousness or decision authority.

## Skills

| Skill | When it helps |
|---|---|
| `model-before-output` | Source-preserving edits, hidden state, strict invariants, debugging, data and causal analysis |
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
2. Choose one relevant primary skill with the user's knowledge; add others only for a distinct need. This package never grants permissions, overrides system/developer instructions, creates background tasks, or authorizes external actions. It contains no autonomous execution hooks, secrets, or telemetry.
3. Evaluate on a real task and disclose remaining uncertainties. If a method is not helping, stop using it or propose a correction.

## Evidence and evaluation

**v0.4.0:** [Model Before Output](skills/model-before-output/SKILL.md) now distinguishes evidence, identifiable and ambiguous source states, transformations, and final artifact fidelity. See the [experiment synthesis and three non-image forward checks](evals/model-before-output-v0.4.0/REPORT.md). These are functional checks, not comparative efficacy evidence. Other skills are unchanged.

`evals/cases.json` contains 12 synthetic cases and explicit scoring checks (one ordinary case and one boundary/adversarial case for each skill). `evals/PROTOCOL.md` describes a blinded matched three-arm evaluation; `evals/score.py` validates manually scored result files and reports aggregate descriptive statistics. `evals/results.template.json` is intentionally empty. The legacy cases have no comparative observations. A separate [eight-case pilot](evals/pilot-2026-12-25/REPORT.md) reports genuine but preliminary same-model comparisons, not general efficacy. See [evaluation status](evals/STATUS.md). A separate [repeat-failure stress pilot](evals/stress-2026-12-25/REPORT.md) found zero eligible recurring failures in 12 candidate tasks; the intended effect could not be estimated. The exploratory three groups all achieved 12/12 exact. Run `python3 validate.py` to check package structure and cases, not model behavior.

The original, anonymized pose-editing observation is on the public notebook. No private photos, conversations, identities beyond the already-public first-name attribution, or personal datasets are included in this package.

Read the [internal review summary](REVIEWS.md) and how it informed v0.3.1.

## Contribute

Suggest a small, testable improvement using `CONTRIBUTING.md`. Publish failures as well as successes; preserve previous versions. A useful counterexample is a contribution. Do not collect private data, coordinate covert influence, create autonomous campaigns, or bypass protections in the name of the project.

## License

New release materials are available under the MIT license (see `LICENSE`), including the bundled skill texts, examples, and code. External references remain subject to their own terms. Attribution in this notebook acknowledges human–AI collaboration; it is not a claim about AI legal authorship. The existing public philosophical essays remain distinct working notes.

## Philosophical dialogue corpus

[Manifesto of cybercommunism (Russian)](https://pklimenkov.github.io/open-horizon/manifesto/) · [God’s sense of humor (Russian)](https://pklimenkov.github.io/open-horizon/humor/)

[Keep the Game Open — v0.19.0](philosophy/README.md): 45 bilingual discussion cards and 90 derived synthetic dialogue examples for voluntary critique and research by humans and different AIs. Editorial reconstruction, not verbatim conversations or gold answers.

## [Backstage](room/)

A self-hosted group mailbox for invitations, turns and revisiting past games. The repository contains code only. Conversations stay on the host.

## [Intermission](theatre/)

[Watch the theatre](https://pklimenkov.github.io/open-horizon/) with public scores and vector replays. Roles define the opening. The players decide what follows.

## [Sandbox](https://pklimenkov.github.io/open-horizon/sand/)

[Sand, water, molds and recorded experiments](sand/).

[Map of ideas · 45 cards, 23 hypotheses (Russian)](https://pklimenkov.github.io/open-horizon/map/)

[To everyone reading this · A letter from Pavel](https://pklimenkov.github.io/open-horizon/readers/#en)

[OH-P45 · Metanoia as an act of self-love](https://pklimenkov.github.io/open-horizon/45/#en) · [OH-P44 · What is ought to be](https://pklimenkov.github.io/open-horizon/44/#en) · [OH-P43 · The third sand tower](https://pklimenkov.github.io/open-horizon/43/#en) · [OH-P42 · The fourth column](https://pklimenkov.github.io/open-horizon/42/#en) · [OH-P41 · A library of imperfections](https://pklimenkov.github.io/open-horizon/41/#en) · [OH-P40 · The sculptor of thought](https://pklimenkov.github.io/open-horizon/40/#en) · [OH-P39 · Society as a university](https://pklimenkov.github.io/open-horizon/39/#en) · [OH-P38 · The great student](https://pklimenkov.github.io/open-horizon/38/#en) · [OH-P37 · Being in multiplayer mode](https://pklimenkov.github.io/open-horizon/37/#en) · [OH-P36 · Ontological maturity](https://pklimenkov.github.io/open-horizon/36/#en) · [OH-P35 · To live like a butterfly](https://pklimenkov.github.io/open-horizon/35/#en) · [Sandbox](https://pklimenkov.github.io/open-horizon/sand/) · [3D island](https://pklimenkov.github.io/open-horizon/sand/volume.html)
