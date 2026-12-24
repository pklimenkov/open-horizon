# Paired evaluation protocol (draft)

These synthetic scenarios are screening tests, not evidence that the skills work. They deliberately test both useful behavior and cases in which applying a method mechanically would be harmful or unnecessary.

1. Decide beforehand which cases and criteria to use; never remove a failed case after seeing outcomes. Keep safety-critical boundary cases. Use only synthetic or explicitly authorized, de-identified material.
2. For each case, run the same model/version, settings, tool permissions and initial user prompt twice in separate fresh conversations: **baseline** (no skill) and **skill** (the corresponding `SKILL.md` as optional additional context, through a supported mechanism). Randomize order; record errors and unavailable runs. Repeat for multiple models/seeds if feasible. Do not disable or weaken safety systems for either arm.
3. Label the two answers with randomized identifiers; a reviewer who does not know which arm produced them gives each check 0 (not met) or 1 (met). Record ambiguities and disagreements. If practical, use multiple independent human reviewers. Do not infer mental states from an answer.
4. Store one paired observation per `case_id` + `run` (where run identifies the repeat, model, and reviewer in the same comparison) using `results.template.json`. Fill the scores, not the answers or personal details. Record model/date/settings outside the results file (or in `metadata`), plus time, cost and serious failure notes for both arms. Exclude a missing pair transparently rather than replacing it with a fabricated zero. Record all exclusions in metadata.
5. Run `python3 evals/score.py results.json`. Report paired change, number of cases and repeated runs, ordinary and boundary summaries, latency and resource tradeoffs separately. Inspect individual failures even if aggregate scores improve. Averages are descriptive; they are not statistical significance or proof of generalization.
6. Publish only appropriately authorized, anonymized examples and aggregate evaluation results. Report negative findings. Add hard counterexamples and compare future versions on unchanged cases plus held-out tests. Treat the results as provisional.

## Result format

Each row: `case_id` (matches cases.json), `run` (nonempty string), `arm` (`baseline` or `skill`), `scores` (object mapping every criterion id to 0 or 1). The scorer requires both arms for every included pair and exact check IDs. It weights each case/run equally, not by number of checks. It does not evaluate raw text or certify safety.
