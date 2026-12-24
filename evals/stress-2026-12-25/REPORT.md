# Repeated-failure stress-test pilot — 2026-12-25

**Primary comparison not estimable.** No candidate task met the predeclared repeated-failure eligibility rule. This is a feasibility finding, not evidence that the method fails or succeeds. The three-arm exploratory fallback reached the ceiling again.

| Batch | Candidates | First unguided attempt, exact | Second unguided attempt, exact | Repeated-failure eligible | Exploratory A/B/C exact |
|---|---:|---:|---:|---:|---|
| 1 — source transformations | 6 | 6 | 6 | 0 | 6 / 6 / 6 |
| 2 — optimization and ambiguity | 4 | 3 | 4 | 0 | 4 / 4 / 4 |
| 3 — dense graph and approximate projections | 2 | 2 | 2 | 0 | 2 / 2 / 2 |
| Total | 12 | 11 | 12 | 0 | 12 / 12 / 12 |

Three fallback arms: baseline, revised Model Before Output v0.3.0, generic carefulness guidance of near-matched length (692 and 675 whitespace words respectively). Each arm got both earlier answers, the original task and identical feedback (names of failed fields only). All arms: **67/67 exact field checks and 12/12 exact final artifacts**. No eligible repair denominator; a zero-count repair rate is undefined. 24 actual screening responses plus 36 actual exploratory retry responses; no exclusions or fabricated answers.

The sole first-attempt failure was H02: the first answer claimed completion in 15 units, but Y-resource jobs C [7,10) and H [9,11) overlapped. A fresh ordinary retry with failed-field feedback corrected the schedule and found the true optimum of 16. The exact evaluator required all fields, including lexicographic tie-break, not just a plausible schedule. H02 was not eligible because the error did not recur.

## Method and limitations

Candidate tasks involved identity migrations, FIFO accounting, state reconstruction, 3D geometry edits and projections, packing, schedule optimization, ambiguous view reconstruction and graph repair. Gold artifacts come from deterministic code or exhaustive/subset-DP search; exact structural equality ignores map ordering, preserves arrays and types, and rejects extra keys. Each batch's plan with prompts, gold and selection rule was written and hashed locally before its own first answers. Batch 2 and 3 were adaptively harder after prior screening ceilings; not a single prospective fixed trial. The final batch was the announced stopping point. Guidance was fixed before retry arms.

For each batch two separate same-parent-model sessions answered its tasks. The second saw the first answer and failed-field diagnostics. Eligibility required the same erroneous top-level field in both attempts, excluding structure-only failure; it is a proxy for repeated structural error, not proof of identical underlying cause. If none eligible, predeclared exploratory comparison included all candidate cases. No task from another batch was selected based on arm results. Three more separate same-model sessions answered each batch with matching history, one without additional guidance, one with the skill, and one with generic guidance. Text-only; no external tools, calculators, solution code or gold permitted for answering (only input reading/output writing). The evaluator ran code afterward. Exact backend snapshot, costs, internal tokens and latency unavailable. All tasks were synthetic and authored by us; no external independent models or human evaluators. Multiple tasks in each session are not independent trials. Local timestamps and hashes are not third-party preregistration. These published tasks are now public, not held-out.

No observed repeated failure implies this setup cannot test the intended intervention. It does not imply 100% task reliability generally, nor does the tie establish equivalence. This differs from the original photo-editing problem, where a reasoning model guided a separate probabilistic generator that could violate structural constraints.

## Reproduce

[Batches 1](batch1/plan.json), [2](batch2/plan.json), [3](batch3/plan.json) contain the fixed plans with gold, actual answer files, screen scores, selection, summary, guidance, source generator, input hashes, and scoring script. For each directory, run its make_cases.py in a scratch copy to regenerate the plan/questions/first input; verify prereg-sha256.txt; then run experiment.py screen2, experiment.py arms, experiment.py summary against the stored answers. The three final answer filenames are assigned via selection.json; arm mapping was deterministic. Verify input-sha256.json after regenerating. See machine-readable [combined summary](summary.json).

## Next step

Stop escalating synthetic difficulty in search of a favorable result. Collect real repeat-failure traces when they occur during authorized tasks (privacy-preserving and with objective verification). For image editing, compare identical original images, repeated error histories, and actual generator outputs with/without an explicit structural representation. For software, use immutable failing artifacts and independently run regression tests. Decide eligibility before exposing the repair arms. This is a better route to estimating whether the method helps under its **intended** conditions.
