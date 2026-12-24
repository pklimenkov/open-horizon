# Internal review of v0.2.1, incorporated in v0.3.0

Three separate agent reviews in the same model environment were requested by Pavel. These are summarized judgments, not outside endorsements, independent models, or experimental efficacy measurements.

| Perspective | Finding | v0.3.0 response |
|---|---|---|
| Practical engineering | Source anchoring and changing representations after repeated errors are valuable; an attractive skeleton is not proof of correct geometry. | Explicit check evidence and PASS/FAIL/UNKNOWN; stop when the tool cannot enforce a constraint; use the simplest sufficient representation. |
| Agency and ethics | Counting options ignores distribution of harm and power; safe boundaries sometimes protect freedom. | Consider who bears risk, time horizon, inaction, necessary proportional restrictions and review. |
| Agency and ethics | Consent is specific, informed, voluntary and revocable; unnecessary confirmation can undermine useful delegation. | Distinguish delegation from consent to bind other people; avoid redundant questions. |
| Agency and ethics | Absence of immediate danger does not make mediation safe when there is chronic coercion or retaliation. | Check power imbalance, safe refusal, independent support and non-reconciliation routes. |
| Reasoning | Source repetition is not independent confirmation; the project's own philosophy must be revisable. | Explicit source independence, falsifiability, material blind spots, no artificial objections. |
| Evaluation | Simple tests may show ceiling effects; average score can mask failure on a critical safety criterion. | Three-arm evaluation, fixed critical flags and separate critical-gated means; new synthetic pilot with actual artifacts. |

All reviewers recommended avoiding automatic activation of overlapping skills. The first pilot in fact reached a baseline ceiling; see [results](evals/pilot-2026-12-25/REPORT.md). Further outside evaluation is needed.
