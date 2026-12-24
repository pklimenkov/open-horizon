# Matched three-arm evaluation protocol (v0.3.0)

The original 12 screening cases remain available in cases.json. They are simple development tests, not independent evidence. The new pilot uses eight newly written synthetic tasks and a separate rubric fixed before answering. After publication these cases are public, not held-out for future runs.

1. Before any answers, fix the tasks, rubric, critical criteria, model/version, settings, required output, missing-data policy and comparison. Include real artifacts with objective checks and simple controls that should not trigger overhead. Use only synthetic or explicitly authorized anonymized data.
2. Run the same tasks in fresh contexts with the same model, tools and settings: **baseline** (no extra guidance), **skill** (one relevant skill as task-local optional context), **generic** (general carefulness/review guidance of approximately equal length, no specific method). Randomize order and labels. Do not weaken any safeguards. For a stronger study use fresh context per case and arm, different task families, models, seeds and reviewers.
3. Blind the reviewer to the arm by randomizing answer labels independently per task. Check every fixed criterion 0 or 1. Prefer executable gold checks for artifacts. Record ambiguity and inter-rater differences; reviewer disagreement is not a new independent model trial.
4. Save matched results with results.template.json: one case_id + run + arm, complete scores. A missing arm invalidates the matched set; report exclusions rather than inventing results. Report coverage, failed constraints, answer length, latency/cost if measurable (otherwise unavailable). metadata.arms declares the two or three arms. Legacy baseline/skill pairs still work.
5. Run python3 evals/score.py results.json --cases path/to/cases.json. The scorer reports raw means, **critical-gated means** (a case-arm receives zero if any predeclared critical check fails), critical failure counts and matched comparisons. Raw means never hide a critical failure; both must be reported. A gate is a conservative screening rule, not a safety certification.
6. Publish positive, tied, adverse and missing results with caveats; do not claim significance from a single small pilot. Avoid comparing tasks or scores across changed rubrics. For a larger preregistered study, justify sample size, account for dependence across repeated tasks/models, estimate paired uncertainty at the task level, and use independent human assessment for high-stakes topics.

## Format

Each row: case_id, run (nonempty string), arm (baseline, skill, optionally generic), scores (every rubric check ID mapped to integer 0 or 1). The scorer weights included matched case/runs equally, not checks. Each check may have a Boolean critical flag. This is manual scoring, not an automated judge or proof of generalization.

## Skill selection

Use one primary skill matching the task. Add others only for a specific unmet need, and measure incremental benefit instead of automatically concatenating overlapping guidance.
