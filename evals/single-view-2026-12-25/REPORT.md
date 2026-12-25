# Single-view spatial reconstruction with a targeted kinematic workflow — 2026-12-25

## Question

Following the [controlled ambiguity pilot](../depth-ambiguity-2026-12-25/REPORT.md), test recovery of 3D spatial position from a true one-view observation. No supplemental true view or exact observed landmark coordinates are exposed at any phase.

## Design

Three new original Blender Workbench mannequin scenes (one, two, three people; 90 joints, of which 86 proxy-visible and 4 proxy-occluded). Arm A receives baseline instructions; B the existing Model Before Output skill (692 words); C a specialized single-view workflow (473 words) plus a source-independent numerical least-squares helper. All three are given precisely the same 960x960 front images, calibrated orthographic camera, person IDs via head colors and scaled nominal dimensions. They may compute and project their own hypotheses but obtain no truth, side view or exact observed joint locations. All are independent same-model sessions in this comparison. Files outside allowed inputs were prohibited, not technically sandboxed. The solver in C uses only agent-authored estimates, camera/nominal lengths, optional observed order inequalities and kinematic constraints. It does not choose true depth signs or see the source. It ran successfully; maximum frontal adjustment was under 2 cm in each scene.

Main metric fixed before submissions: mean Euclidean 3D joint-position error against the known source, depth gauge aligned to A pelvis. Secondary metrics: visible front x-z error; depth absolute error; bone length deviation; overlapping-pair depth ordering and uncertainty coverage/width. These compare with one known realization, not a proof of uniqueness.

## Results

| Metric | A baseline | B existing skill | C targeted workflow + solver |
|---|---:|---:|---:|
| All-joint 3D error (cm) | 13.3349 | 9.7753 | 17.8886 |
| All-joint absolute depth error (cm) | 12.7841 | 9.3707 | 17.5068 |
| Visible front reprojection error (cm) | 1.6311 | 1.4742 | 1.3353 |
| Occluded depth error (cm; only 4 joints) | 8.645 | 5.010 | 14.2513 |
| Mean absolute relative bone length error (%) | 1.4826 | 0.0118 | 0.0026 |
| Bones within 15% | 100% | 100% | 100% |
| Correct depth order (eligible pairs) | 14/14 | 11/14 | 11/14 |
| Depth interval coverage (%) | 98.89 | 100 | 95.56 |
| Depth interval width (cm) | 87.6 | 96.64 | 91.4 |

Per-scene depth (cm): P1 A=6.55 B=4.45 C=1.98; P2 A=12.52 B=8.89 C=19.18; P3 A=15.03 B=11.33 C=21.57. All 90 joints in each submission validated. This is a descriptive pilot with one run per group; B has the best 3D accuracy in this set. C is best in front reprojection and bone consistency, but worst in depth; on P1 (one person) C has the best depth. C's recorded initial estimates show 17.64 cm depth error and 18.05 cm 3D error before the solver, versus 17.51 and 17.89 afterward. The solver reduced length error from 0.789% to 0.0026% but did little to correct initial depth inference. This before/after comparison is exploratory, not preregistered. The deliberately invalid flat-depth reference (y=0) has 25.10 cm depth error; all agents improve on it, but it does not satisfy bone constraints. 

## Interpretation

An explicit 3D graph and numerical constraints can restore anatomical consistency without necessarily resolving relative 3D placement of multiple people. The actual hidden depth is still underdetermined from one view. The result is consistent with the distinction between *validity of model structure* and *fidelity to the observed world*. This is not a statistically established benefit of any guidance or evidence that agents have internal spatial experience. C differs in both instructions and tool, not a pure skill-only comparison. Only four joints are flagged occluded in this set; do not generalize to complete limb occlusion, real family photos, or physically feasible motion. Kinematic mannequins are not human joint-limit/physics models.

## Reproduction

Run `blender -b -t 2 -P render_poses.py` to recreate the fronts and truth; `python3 score.py`, `python3 diagnostics.py`, `python3 make_report.py`, `python3 compare.py`; then `blender -b -t 2 -P render_estimates.py` and `python3 render_contact.py` to render candidate figures. Images are original synthetic material only. Source prompt copies have portable paths but plan hashes describe original input files.
