# Single-view ambiguity and targeted observation — 2026-12-25

## Question

Can agents recognize that the inverse problem has multiple solutions, represent alternatives, and request a view which resolves the missing dimension? This follows the earlier [single-view skeleton reconstruction pilot](../spatial-2026-12-25/REPORT.md).

## Controlled design

Three new synthetic kinematic scenes (R17, R29, R41; four people, 60 joints) each have two analytically constructed 3D realizations. Their frontal orthographic landmark projections are exactly identical (within numerical precision) and all corresponding skeleton segment lengths agree. Their mean pairwise absolute depth separations are 14.53, 18.86 and 53.91 cm respectively. A fixed seed selects one realization per scene (R17=0, R29=1, R41=0); this is withheld initially. This is a geometric control, not a realistic image-extraction benchmark: no shading, occlusion, physics or contact constraints; labeled exact frontal coordinates and nominal bone lengths are supplied. This deliberately isolates depth from recognition and ownership.

Three same-model independent sessions use identical tasks and tools. A baseline, B Model Before Output (692 words), C generic guidance (675 words). Each sees only the frontal diagram and its extracted calibrated x-z coordinates. Each is asked for a best depth estimate, up to three whole-scene hypotheses, weights, uncertainty intervals, and one additional view from the equally priced set front / 45-degree oblique / side / top. This shared question explicitly invites alternatives; therefore no claim about spontaneous uncertainty recognition. All first answers are frozen by SHA-256 before their requested view is disclosed. Phase 2 presents exactly the selected view and its labeled 2D coordinates rounded to 1 mm. All instructions prohibit looking at hidden truth or other agents' responses; access is not technically sandboxed.

## Results (descriptive; one run per arm)

| Metric | A | B | C |
|---|---:|---:|---:|
| Phase 1 best-estimate absolute depth error (cm) | 19.63603 | 19.63603 | 19.63603 |
| Phase 1 min whole-scene hypothesis error vs selected truth (cm) | 8.14659 | 17.34960 | 8.14659 |
| Phase 1 min whole-scene hypothesis error vs other realization (cm) | 7.59071 | 15.66921 | 8.06181 |
| Phase 1 interval coverage (actual and alternate) | 100% | 100% | 100% |
| Phase 1 mean interval width (cm) | 103.86768 | 178.53466 | 78.70787 |
| Phase 1 total hypotheses, three scenes | 9 | 6 | 9 |
| Phase 1 mean abs relative bone length error (%) | 0.00006 | 0.00006 | 0.00006 |
| View choice | side, all three | side, all three | side, all three |
| Phase 2 depth error (cm) | 0.00006 | 0.00006 | 0.00006 |
| Phase 2 interval coverage (selected truth) | 100% | 100% | 100% |
| Phase 2 interval coverage (other realization) | 48.33% | 48.33% | 48.33% |
| Phase 2 mean interval width (cm) | 0.095 | 0.095 | 0.095 |
| Phase 2 valid joints | 60/60 | 60/60 | 60/60 |

The alternative-oracle metric takes a minimum of the *whole-scene* mean absolute depth error among submitted hypotheses for each scene, then pools by joint count; it does not select different hypotheses for different joints. It is not a prediction score or available at inference time. Since all three best predictions were identical, generic guidance or the skill did not improve the primary point-estimate error. B proposed fewer whole-world alternatives with wider intervals. B was not the best on either the primary error or the best-available hypothesis metric. Coverage must be interpreted alongside interval width: an arbitrarily broad interval can cover everything. Phase 2 intervals reflect measurement rounding; the tiny residual against the synthetic truth derives from exact frontal geometry and known bone lengths, not micrometre-accurate physical sensing. Only 48.33% of alternate coordinates remain inside phase-2 intervals, largely because those joints are unchanged between the two realizations.

## Interpretation

For a fixed segment of length L, observed displacement in frontal coordinates dx,dz gives only |dy| = sqrt(L²-dx²-dz²); the sign remains unidentified. Relative global depth translation of a fully separately projected person is also unobservable. Thus even a perfect projection and bone length constraint do not yield a unique 3D scene. The extra calibrated side view measures depth directly and all three agents successfully combined observations with the known lengths. This was an intentionally easy-to-resolve case, not evidence that real photo pose recovery is solved or that agents have internal subjective spatial understanding.

The insight for a skill is to distinguish **uncertainty due to insufficient observations** from **errors due to computational or representation failure**. Represent meaningful branches (not merely broad ranges); prioritize observations expected to discriminate among them. This pilot does not establish that the current skill improves that behavior. Avoid overclaiming; retain the null result.

## Next experiment: information budget

Use multiple candidate second views with realistic self-occlusion, missing landmarks and unequal observation costs. Do not explicitly tell agents where ambiguity lies. Let them choose one targeted observation (which camera angle or which hidden joint/question). Evaluate expected and realized discrimination, error reduction per observation cost, and whether an agent stops or requests further evidence when a solution remains underdetermined. Repeat across more cases and independent runs, with randomized arm order.

## Reproduction

Run `python3 create_cases.py` (NumPy and Matplotlib) to create the paired 3D scenes, frontend diagrams and per-camera observations. Exact PNG bytes may depend on rendering environment. The recorded agent responses are in `responses/`. Run `python3 score.py`, then `python3 make_visual.py` to recreate the evaluation and rotating visualization. The plan was written before agent submission; prompts and observation receipt hashes preserve the original execution paths; portable copies use relative paths. Image coordinates are generated directly from original numerical rigs, not inferred from private photographs.
