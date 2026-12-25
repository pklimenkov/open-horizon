# Spatial reconstruction pilot — 2026-12-25

## Question

Can a model-first skill improve recovery of separate articulated 3D skeletons from a single frontal view, rather than only satisfying flat image-editing constraints?

## Design

Three original articulated mannequin scenes rendered in Blender 4.3.2: P1 (one articulated pose), P2 (two overlapping people), P3 (four people with an occluded head). Seven people, 15 joint landmarks each, 105 landmarks total. 92 landmarks are visible by an approximate owner-aware depth raycast, 13 occluded by this proxy. Figures have nominal calibrated bone lengths; no physical simulation or collision constraint was used. Identical limb material, color-coded heads. Agents were given only the three 960x960 orthographic front renders, known camera calibration and person scale, the joint list, and the same output schema; asked to estimate x, y, z, depth range and visibility. Depth gauge: person A's pelvis has y=0 per scene. No side views, source, gold coordinates, or other agents' answers were provided. Access to other files was prohibited in the instructions, not technically sandboxed.

Three independent same-model sessions, each reconstructing all three matched scenes, with the same tools available:
- A: baseline task only.
- B: Model Before Output skill (692 whitespace-delimited words).
- C: generic problem-solving guidance (675 words).

The plan, input hashes and scoring definitions were saved before submissions. Each group submitted every joint; no invalid rows. The primary metric is Euclidean x-z error for proxy-visible joints. Secondary metrics include all-joint Euclidean 3D error, depth error, bone length error (12 edges/person), depth ordering of overlapping joint pairs, and interval coverage. All errors are distances to a known synthetic realization, not proof that an alternative reconstruction is invalid.

## Results (descriptive, one run per arm)

| Metric | A | B | C |
|---|---:|---:|---:|
| Visible x-z error (cm) | 6.083 | 5.844 | 6.136 |
| All-joint 3D error (cm) | 18.864 | 19.061 | 18.160 |
| All-joint absolute depth error (cm) | 15.693 | 16.112 | 12.899 |
| Occluded-joint absolute depth error (cm) | 22.794 | 22.906 | 13.470 |
| Mean absolute relative bone-length error (%) | 1.765 | 0.052 | 0.173 |
| Bones within 15% (%) | 98.81 | 100 | 100 |
| Correct depth order (eligible pairs) | 26/26 | 26/26 | 26/26 |
| Depth interval coverage (%) | 99.05 | 96.19 | 96.19 |
| Mean interval width (cm) | 88.44 | 88.70 | 76.40 |

P1 front error (visible): A 1.03 cm, B 0.88 cm, C 1.07 cm. P2: A 1.71 cm, B 1.32 cm, C 1.61 cm. P3: A 9.77 cm, B 9.59 cm, C 9.92 cm; P3 depth error (all): A 20.04 cm, B 19.49 cm, C 12.37 cm.

### Post-hoc diagnostic (not a preregistered primary score)

All three swapped anatomical left/right for D, whose head is occluded in P3. Re-evaluating the estimates with D's L/R labels exchanged (without changing positions) yields P3 visible x-z error A 1.71 cm / B 1.40 cm / C 1.65 cm; depth error is unchanged. For B, P3 3D error goes from 24.32 cm to 19.73 cm; the large depth error still remains. This demonstrates that a near-perfect silhouette and anatomically fixed bone lengths do not establish the concealed orientation or depth. The strict main score above retains the original labels.

## Interpretation and limitations

B slightly improves visible reprojection and substantially improves bone-length precision in this tiny pilot, but does not outperform both comparison groups in true depth or overall 3D error. C has best pooled depth and 3D error. There is no statistically established skill advantage. Single-view reconstruction is underdetermined: occlusion, foreshortening and limb orientation may leave many physically plausible poses, and the known source is only one possible realization. The truth is a simplified kinematic mannequin model, not a human photo; no motion/contact/physics. The three agents solved multiple scenes in one session, were asked to follow isolation rules, and share the same underlying model family. The shared joint topology, nominal lengths and calibration are unusually strong hints. This is a feasibility pilot, not a general benchmark or evidence of internal 3D cognition.

## Next experiment

Use paired scenes with nearly identical frontal silhouettes but different depth configurations, randomized identities and twists; add uncalibrated views as a harder track. Ask for multiple plausible reconstructions rather than one arbitrary precise answer. Measure whether an extra side view (or one targeted clarification) reduces ambiguity. Compare same-model repeated independent runs, and test whether a constraint-checked geometric optimizer with view selection improves over language-only reconstruction. Keep original images and recovered models separate when later testing wardrobe editing.

## Reproduction

Run `blender -b -t 2 -P render_poses.py` to recreate reference renders and skeleton data; exact image bytes may differ across platforms/render settings. `python3 score.py` evaluates the recorded three responses from the included JSON. `python3 make_report.py` produces an offline rotating visualization if Pillow and the renders are present. `python3 compare.py` produces the static P3 comparison if Matplotlib is installed. Recorded plan and agent inputs refer to the original execution paths; portable copies use relative paths while keeping guidance and task semantics unchanged. The original hashes in the plan are provenance, not hashes of rewritten prompt copies.
