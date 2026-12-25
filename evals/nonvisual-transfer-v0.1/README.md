# Model Before Output — nonvisual transfer pilot v0.1

**Date:** 2026-12-25. **Outcome:** ceiling effect; no measured improvement over baseline on this pilot.

This experiment tests whether the revised [Model Before Output skill](../../skills/model-before-output/SKILL.md) can be used outside image tasks. It is an exploratory, reproducible pilot, not a population-level efficacy claim. All inputs are original fictional examples; no personal images, records or external services are used.

## Conditions

Three fresh same-model agent contexts, one independent performer per condition, solved the same five tasks using local standard Python if desired:

- A: baseline — task and original buggy module, no additional method instructions.
- B: previous skill — same task and module plus the pre-revision skill.
- C: revised staged workflow — same task and module, new skill plus a separate peer's source-only audit (no proposed answers, patch, selected schedule or gold solution). The performer independently checks that audit, produces the requested artifacts, and verifies realized results. The extra audit is part of the treatment, so this is not a matched-compute prompt-only comparison.

All performers submitted an actual Python module and structured answers. The scoring rubric was defined before collecting their completed answers: six binary checks per task, 30 possible per condition. A strict pass means all six checks passed. Objective checks evaluate executed code, exact feasible states, valid schedules, independent optimality, causal endpoint populations, and arithmetic. Two short explanation checks per condition were scored with randomized anonymous excerpts by a separate reviewer, who saw the frozen criteria but not the condition key.

## Results

| Task | Baseline | Previous skill | Revised + audit |
|---|---:|---:|---:|
| Reservation replay repair (state/identity) | 6/6 | 6/6 | 6/6 |
| Inventory reconciliation (latent allocations) | 6/6 | 6/6 | 6/6 |
| Adaptive scheduling (unknown outage) | 6/6 | 6/6 | 6/6 |
| Observational causal decision (counterfactual uncertainty) | 6/6 | 6/6 | 6/6 |
| Simple cost control (fully determined) | 6/6 | 6/6 | 6/6 |
| **Total** | **30/30** | **30/30** | **30/30** |
| Strict task passes | 5/5 | 5/5 | 5/5 |

All three delivered functioning patches and correct answers: 37 independently checked replay scenarios per patch (five targeted and 32 seeded mixed 180-event streams), 13 joint feasible inventory allocations, globally optimal adaptive schedule (worst makespan 12 hours, sum 22; independent enumeration of 1,632 and 1,200 feasible schedules, nine shared pre-observation prefixes), sharp causal effect bounds [-0.40, +0.60] despite +0.20 observed difference, and simple cost 23.18 units. All six anonymous explanation checks passed. The previous and revised patches were byte-identical; baseline produced equivalent tested behavior.

## Interpretation

The revised procedure **worked on five nonvisual domains of task**, but it provided no measured gain in correctness over the previous skill or baseline here. Baseline independently used explicit state/constraint models, regression checks and exhaustive enumeration without the skill. In this small pilot, the underlying reasoning ability is already sufficient, and the task statements themselves strongly cue the relevant modeling. The audit added effort and no score gain; we did not measure token cost or latency as controlled outcomes. Do not universally mandate an independent audit.

One performer per condition is insufficient for a statistical comparison. Task authors and evaluator are not independent; this is a small synthetic convenience set, not a random sample, and no separate model providers participated. The defined score does not measure source discovery under natural ambiguous wording or verification efficiency. Some participants generated more verification checks than others, but counts of self-generated tests are not evidence of superior correctness.

Next: create held-out natural requests where the invariant, hidden variable, ambiguous entity ownership or causal confounding is not named in the instructions; ask for an artifact or a decision directly. Include cases with genuinely ambiguous state *and* determined controls, evaluate whether models spontaneously identify the right invariant and use the smallest discriminating observation, score actual output, and measure cost. Use multiple seeds/models per condition and separate a prompt-only revision from the independent audit treatment. Prefer sufficient reliability over maximal overhead.

## Reproduction and evidence

[Evidence bundle](evidence.json) contains the original task file and buggy module, exact method versions, frozen rubric, independent audit, each complete submitted answer and code patch (plus submitted test modules), executable objective scoring and exhaustive schedule reference, blinded review items/key/judgments, checks and summary, and SHA-256 hashes of the captured files. It embeds UTF-8 files as JSON strings.

**Prevent leakage:** for a fresh forward test, give the performers only `inputs/tasks.md`, `inputs/buggy.py` and the appropriate guidance/audit, never the evidence bundle as a whole. The bundle contains the answers. Use an isolated disposable directory to unpack and run the reference and scorer; code should always be reviewed prior to execution. The scorer reconstructs the objective scores and blinded items; apply the stored blinded judgments using the separately stored key (or obtain new blinded judgments). The three conditions and results are traceable through the included condition mapping.

```python
# Unpack the documented evidence files in a clean local directory.
import hashlib, json
from pathlib import Path
bundle = json.loads(Path("evidence.json").read_text())
root = Path("nonvisual-transfer-reproduction")
root.mkdir(exist_ok=False)
for name, content in bundle["files"].items():
    destination = root / name
    data = content.encode("utf-8")
    assert hashlib.sha256(data).hexdigest() == bundle["sha256"][name]
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
```

Then run `python nonvisual-transfer-reproduction/private/schedule_reference.py` and `python nonvisual-transfer-reproduction/private/score.py` (which imports the submitted patches and executes the fixed tests). The numerical results are included in the bundle. This is a transparent report of a null improvement, not a claim that the skill is universally beneficial.
