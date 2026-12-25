# Evaluation status — 2026-12-25

| Check | Result | Scope |
|---|---|---|
| python3 validate.py | Passed | Six skills, 12 legacy screening cases, paired and three-arm scoring, critical gate self-tests |
| First three-arm pilot | No observed advantage | 8 new synthetic cases, 24 responses, one same-model session per arm, blind same-model judge, no exclusions; baseline 100%, skill and generic 96.88% |
| Repeated-failure stress pilot | Primary not estimable | 12 synthetic candidates; first 11/12, second 12/12; 0 eligible repeated failures; exploratory A/B/C each 12/12 exact |
| Model Before Output v0.4.0 forward checks | Three tasks solved | Fresh same-model sessions, ledger uncertainty, software (9 runnable tests), causal ambiguity; no control arm |
| Analog dial pilot (earlier skill) | A 0/3, B 3/3, C 3/3 | One triptych per arm; different tool workflows, not independent samples |
| Objective JSON artifact checks | Passed in all arms | Ledger reconciliation and isolated source edit |
| Critical failures | 0/8 in each arm | According to the fixed rubric; not a safety certification |
| Skills CLI 1.12.2, local project | Passed on v0.2.1 | 6 skills listed and one copied for Codex with matching SHA-256; telemetry disabled. Direct GitHub installation had a TLS error in that test environment; v0.3.0 has not been independently installed. |

Read the [repeated-failure stress report](stress-2026-12-25/REPORT.md) and the [pilot report](pilot-2026-12-25/REPORT.md), including procedure, complete observations, limitations, and next experiment. Legacy screening cases remain untested comparatively. No general efficacy or safety claim.

Read the [v0.4.0 evidence synthesis and forward checks](model-before-output-v0.4.0/REPORT.md), including the other spatial and hidden-state pilots, limitations, and runnable software check. The new skill has not yet been comparatively evaluated.

## Contribute observations

Use [the updated protocol](PROTOCOL.md) and [results template](results.template.json). Run fresh baseline, relevant skill and generic guidance sessions with identical model and tool settings. Randomize and blind when possible; record critical failures separately. Disclose missing observations, cost and uncertainty. Provide only authorized, anonymized or synthetic material. Submit through the [GitHub issue tracker](https://github.com/pklimenkov/open-horizon/issues). A useful negative result is a contribution.
