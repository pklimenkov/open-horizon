# Relative edit under hidden-state ambiguity — 2026-12-25

## Question

Following the [hidden-limb target edit](../hidden-limb-edit-2026-12-25/REPORT.md), test whether an agent can predict a relative motion of an occluded limb when the desired final point is not given.

## Design

Two unique synthetic Blender Workbench frontal images, with known nominal dimensions and calibrated orthographic camera. Q1 shows the left elbow and a short part of the forearm, with wrist hidden behind a panel. The requested operation is +30 degrees about the world x axis through the original elbow, moving wrist only. Q2 hides the entire left arm including the left shoulder center. The requested operation rotates the left elbow and wrist rigidly by +30 degrees about the world z axis through the original shoulder. No target endpoint or extra view is provided.

Crucially, Q2 has two separate realizations of the true arm, with y-depth signs reflected about the shoulder plane. Their input RGB arrays are exactly identical: 0 differing pixels of 921,600. Shadows and cavity shading are disabled; the occluder is a fixed solid block. Q2 is presented **once**, without information about the two truths. Each response is scored against both, equally weighted. Q1 is a different partially occluded scene. The fixed source camera and actual panel dimensions, model scale and skeleton lengths are supplied. No other images or true coordinates are given. Continued agents from previous pilots: A baseline; B existing Model Before Output skill; C targeted spatial instructions and optional solver. All can calculate. Same sessions, one response per condition. Allowed-file restriction is instructional, not technically sandboxed.

Each response is a 15-joint source, primary edit of precisely the specified moved joints, and optional two alternate hypotheses with corresponding edits. The evaluation computes exact expected rotation from the agent's own estimate and from each true source separately. The preregistered constraint pass requires max residual <= 0.1cm and both left-arm lengths within 5%; unedited joints unchanged by representation. Compare final moved joint mean Euclidean 3D error and x-z front projection error; distinguish source inference and operator residual. The best feasible hypothesis per true world is an **oracle evaluation**, not something available to the agent when predicting.

## Results

All six primary edits and all twelve alternatives (2 per input per agent) satisfy declared geometric constraints. No unedited joint is modified. Rounded values below:

| Condition | Q1 primary final 3D (cm) | Q1 best feasible candidate (cm) | Q2 primary 3D equal-world mean (cm) | Q2 primary front equal-world mean (cm) | Q2 oracle best-candidate mean (cm) |
|---|---:|---:|---:|---:|---:|
| A baseline | 4.78 | 4.78 | 31.24 | 16.09 | 13.25 |
| B existing skill | 6.53 | 6.53 | 31.60 | 16.71 | 17.77 |
| C specialized | 9.98 | 2.25 | 31.21 | 15.66 | 12.08 |

The primary Q2 result is closer to one world than the other for every agent: A 13.25 / 49.24 cm, B 17.77 / 45.43, C 12.08 / 50.34. All independently explicitly acknowledge ambiguity and include a depth-reflected alternative. The alternative close to the given truth reverses with the truth world.

## Identifiability bound

For Q2 the actual elbow positions differ by 40.956 cm and actual wrist positions by 64.252 cm. Since the rotation has the same true pivot and orthogonal matrix in both worlds, these 3D separations remain unchanged after motion. The predicted frontal *joint projections* now differ by 20.478 and 32.126 cm, respectively (not necessarily visible pixels, since the panel can still occlude joints).

For any fixed point estimate of a given joint, the triangle inequality gives an equal-weight mean distance to the two worlds at least half the world separation. The corresponding lower bound averaged across the two moved joints is **26.302 cm 3D**, **13.151 cm front-plane error**. This applies to any point prediction from this identical image, including a randomized prediction in expectation under equal and independent world selection. A multi-hypothesis set can include both, but cannot select the true world without additional discriminating information. A posterior mean may violate kinematic constraints, so these lower bounds need not be attainable by a single valid skeleton.

## Interpretation

The prescribed relative rotation is well determined given its input state; the input state is not uniquely observable. The operator is executed correctly by all groups, but the result is incorrect when the hidden-state inference is incorrect. In contrast with the previous absolute-endpoint edit, exact relative motion requires a state estimate or conditional outputs. This is a constructive non-identifiability example, not a proof of limitations for all photos or general intelligence. It supports representing hidden state as hypotheses rather than manufacturing a unique answer, and choosing verification appropriate to the requested transformation. This small, non-independent pilot does not establish a comparative benefit of the general or specialized skill; the baseline also expresses uncertainty; C's lower oracle score does not demonstrate correct hypothesis selection.

No physical joint-angle, contact, collision or animation checks; schematic mannequin only. The diagnostic front-uncovered renders remove the panel solely *after* submissions and are not agent inputs.

## Reproduction

Run `blender -b -t 2 -P render_poses.py` to recreate the known sources; then `python3 score.py`, using input calibration and submitted answers; `blender -b -t 2 -P render_results.py`, then `python3 make_board.py`. Exact decoded-pixel equality was verified for the original renders; different renderer versions may change pixel values, but the geometric pair and recorded inputs are fixed. Plan and source-coordinate hashes record the original trial.
