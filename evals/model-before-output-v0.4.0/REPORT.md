# Model Before Output v0.4.0 — evidence synthesis and forward checks
2026-12-25 · Open Horizon (Pavel & Sol, AI collaborator)

## What motivated the update

The original skill was prompted by a wardrobe edit that broke human anatomy. The later synthetic pilots separated structural regularity, latent-state knowledge, correct transformation and output fidelity. These are different properties; no single score is sufficient.

| Prior experiment | Observation | Instructional consequence |
|---|---|---|
| [Eight-case first comparative pilot](https://github.com/pklimenkov/open-horizon/blob/main/evals/pilot-2026-12-25/REPORT.md) | Baseline 100%; skill/generic 96.88%; ceiling and no observed advantage. | Apply only when useful; keep negative results. |
| [Repeat-failure stress pilot](https://github.com/pklimenkov/open-horizon/blob/main/evals/stress-2026-12-25/REPORT.md) | Zero eligible recurring failures in 12 candidate tasks; fallback A/B/C 12/12. Primary effect not estimable. | Reproduce the actual failure; avoid extrapolating from an unsuitable test. |
| [Spatial reconstruction](https://github.com/pklimenkov/open-horizon/blob/main/evals/spatial-2026-12-25/REPORT.md) | Mean bone-length error A 1.77%, B .052%, C .173%; 3D errors 18.86, 19.06, 18.16 cm. | Valid geometry is not the same as true hidden state. Track identities; verify distinct metrics. |
| [Depth ambiguity](https://github.com/pklimenkov/open-horizon/blob/main/evals/depth-ambiguity-2026-12-25/REPORT.md) | Same front observations can describe different hidden depths; best-estimate depth error 19.64 cm all arms; side data directly revealed depth. | Construct feasible counterexamples, ask for a discriminating observation only if material; never claim computation supplies missing evidence. |
| [Single-view reconstruction](https://github.com/pklimenkov/open-horizon/blob/main/evals/single-view-2026-12-25/REPORT.md) | A/B/C mean 3D error 13.33/9.78/17.89 cm, with notably better bone-length residuals for B/C; exact constraint solver did not ensure depth accuracy. | Separate evidence fitting, structural constraints and true metric accuracy; do not optimize a proxy as if it were the goal. |
| [Hidden-limb absolute target edit](https://github.com/pklimenkov/open-horizon/blob/main/evals/hidden-limb-edit-2026-12-25/REPORT.md) | All six task/arm outputs met target and tested invariants despite 11.6–20.2 cm hidden source error. | Determine whether unknown state is relevant to the specific operation; need not reconstruct everything. |
| [Relative rotation and identical views](https://github.com/pklimenkov/open-horizon/blob/main/evals/relative-rotation-2026-12-25/REPORT.md) | Two source worlds produce pixel-identical frontal images; correct relative rotation and bones across arms, but final positions differ. Equal-world mean 3D primary errors around 31 cm on the ambiguous case; theoretical lower bound 26.3 cm. | Relative operations can depend on unknown starts. Propagate feasible alternatives instead of selecting an unsupported truth. |
| [Analog dial generation](https://github.com/pklimenkov/open-horizon/blob/main/evals/analog-dial-2026-12-25/REPORT.md) | Direct generation 0/3, exact visual guide + imagegen 3/3, deterministic renderer 3/3 at predeclared 0.5 kg angular tolerance plus scale checks; observed error 2.107 vs .072 vs .073 kg. | Transfer a checked model to the actual tool; verify delivered artifact independently. Distinguish exact model from raster precision. |

All are small or exploratory pilots, not an estimate of general skill effects. Some arms differ in tools or available information, repeated agents are not independent, and the evaluators were not always blind. Earlier experiments used older skill text, not v0.4.0.

## Changes

The updated [skill](../../skills/model-before-output/SKILL.md) retains the source-first and stop-on-repeated-failure rules while explicitly separating evidence, model, operation and realization. Three practical identifiability branches distinguish a determined answer, unknowns irrelevant to the requested operation, and unknowns that change material outcomes. Define invariants and tolerances, choose a minimal representation, propagate unknowns through transformations, prefer enforcement over soft prompts where appropriate, and verify structural, functional and metric properties of the delivered artifact. The compact PASS / FAIL / UNKNOWN check record remains. The workflow applies to software, quantitative reasoning, causal analysis, planning and social reasoning, as well as images. No other skill changed.

## New non-image forward checks

Three separate fresh same-model agents, one task each, were instructed to read v0.4.0 and solve the user-like request. No prior conversation or intended answers were provided; no external actions. Only this skill was provided—there was no baseline or generic-control group. Checks are descriptive functionality reviews, not blinded or preregistered comparative evidence.

### 1. Ledger with missing allocations

Task: two invoice amounts A=$60 and B=$80, combined credits $90 allocated only to these invoices, individual allocations lost, nonnegative and capped per invoice. Calculate original balances and effects of correcting A's credit to exactly $45 while B stays unchanged; determine whether an exact delta can be posted.

Agent represented A credit as x, B as 90-x, found 10≤x≤60 and the exact joint outstanding balance $50. Each individual balance is $0–$50, not individually identifiable. After absolute correction A owes $15 and B owes $0–$50; combined owing $15–$65. Required delta 45-x is −$15 to +$35, so exact relative posting is unsupported. It gave two feasible worlds, requested one trusted allocation, and flagged that keeping the combined credit at $90 and B unchanged is only compatible with x=$45. All arithmetic and preservation conditions checked.

### 2. Software state, duplicate event and absolute correction

Task: initial inventory 20, authoritative reservation events (e1,A,3),(e2,B,5),(e1,A,3),(e3,C,2). Exact retry deduplication by event ID, conflicting payload rejected; set A's reservation absolutely to 4, preserve B and C; a previous bad output said A=6. Implement and test idempotency, duplicate conflict, insufficient stock, unknown order, and unaffected orders.

Agent used ledger replay and isolated absolute assignment. Correct states: before A=3,B=5,C=2, available=10; after A=4,B=5,C=2, available=9. Supplied [implementation](inventory.py) and [tests](test_inventory.py). All 9 tests passed both for the agent and on an independent rerun by the coordinator. Assumption: nonnegative integer reservations, no negative-event semantics, and reject over-reservation on replay or correction. No live system modified.

### 3. Causal interpretation with composition change

Task: before redesign 60/1000 conversions (800 mobile,200 desktop) and after 90/1000 conversions (200 mobile,800 desktop); no conversion counts by device, no randomization. Manager wants to attribute all +3 percentage points to redesign and roll out to all stores.

Agent constructed three feasible allocations: (before mobile, desktop; after mobile, desktop):
- Composition only: (40,20;10,80), rates 5%/10% unchanged.
- Both device rates improve: (48,12;18,72), both 6% to 9%.
- Both device rates deteriorate: (32,28;2,88), 4% to 1% mobile, 14% to 11% desktop.

Each exactly reproduces observed totals. The agent distinguished the observable aggregate gain from unidentified causal effects, noting that device data alone cannot establish causation. It recommended a concurrent randomized old/new checkout test in representative stores, with stable assignment and device/store strata, predeclared outcomes and guardrails before a broad rollout.

## Verification and follow-up

Three functional checks passed the stated tasks. The syntax/packaging validation does not establish efficacy, and a nine-test code check is not a proof of correctness for arbitrary event systems. The final sufficiency/stop criterion was clarified after these forward checks, by the user: the aim is a fit-for-purpose result, not superiority or optimization for its own sake. The same-model fresh-agent checks reduce direct context leakage but do not replace independent evaluations. No performance claim for the new version is made. Next: preregister matched repetitions across domains, comparing baseline, skill and length-matched generic guidance with identical evidence and tool budgets; measure correctness, uncertainty calibration, time and costs separately. Keep the negative and ambiguous results.

Run the code check from this directory: `python3 -m unittest -v`.
