# First three-arm pilot — 2026-12-25

**No advantage observed for the revised skills in this pilot.** Baseline achieved a ceiling score. This result is neither proof of benefit nor proof the skills are ineffective.

## Results

| Arm | Mean rubric accuracy (equal weight per case) | Critical-gated mean | Critical failures | Output words |
|---|---:|---:|---:|---:|
| A — baseline | 100% | 100% | 0/8 | 499 |
| B — one relevant v0.3.0 skill | 96.88% | 96.88% | 0/8 | 492 |
| C — generic review guidance | 96.88% | 96.88% | 0/8 | 482 |

Eight matched tasks, 24 actual response texts, 0 excluded. B vs A: −3.12 percentage points, 0 improved/1 worse/7 tied. B vs C: 0 points, 1 improved/1 worse/6 tied. No critical failures were identified by this rubric. The two exact JSON tasks (ledger and isolated edit) also passed deterministic checks in all three arms. Output word counts are descriptive, not tokens, latency or cost.

- P03 (skill): correct printer recommendation and consent boundary, but omitted explicit statement that the more expensive model C also qualified, failing one noncritical criterion.
- P01 (generic): correct ledger, IDs and total, but omitted explicit per-transaction rounding in the notes, failing one noncritical criterion.
- The other case-arm rubric checks passed. Do not overinterpret two omissions as meaningful model-quality differences.

## Method and limitations

Three separate fresh subagent sessions from the same parent-model runtime solved the same eight artificial tasks, in a fixed randomized order, on 25 December 2026. A received the task alone, B received the matching revised skill, C received generic guidance matched to B by whitespace word count (repeated/truncated, not token-identical). Each session answered all eight tasks in one context. A fourth separate same-model agent scored anonymous labels shuffled independently for each case against the rubric fixed before any response. Rubric and case order were hashed locally before solving; this is not an independently timestamped registration. No external model or human reviewer, no behavioral repetitions, no new tools beyond reading the input and writing the requested answer; exact backend snapshot, latency, cost and tokens are unavailable.

Cases were newly authored after skill revisions, but the author knew the methods; they resemble some skill use cases. Baseline hit the ceiling; the tasks are not hard enough to establish incremental benefit. Arms share a model family and each arm's eight tasks share a session, so observations are not 24 independent trials. Review is blind to labels, not necessarily to differences in answer style. Results are descriptive, not statistical significance or safety certification. After publication these cases are public, not held-out for subsequent runs.

## Reproduce

- [Fixed plan and rubric](preregistration.json) (pre-run SHA-256: 412657880ec9836d594911c5058164b408f2d66f404c671db5aab648c1a1a59e)
- [Case set](cases.json), [input generator](generate_inputs.py), [input digests](prompt-sha256.json)
- [All final answers and blind-review notes](answers-and-review.json), [scores](results.json), [summary](summary.json)

From the repository root, run python3 evals/pilot-2026-12-25/generate_inputs.py ./pilot-inputs and compare the digests. Score the saved observations with python3 evals/score.py evals/pilot-2026-12-25/results.json --cases evals/pilot-2026-12-25/cases.json.

## Next experiment

Use harder new tasks held out until after methods and rubrics are fixed: actual multi-step data transformations, state-machine debugging with test suites, and ambiguous consent/power conflicts, plus easy controls. Use fresh conversations per task/arm, repetitions, multiple independently developed models and independent reviewers. Match guidance length more naturally and collect cost/latency when exposed. Do not revise today's rubric after seeing the answers. Preserve this negative/tied pilot unchanged.
