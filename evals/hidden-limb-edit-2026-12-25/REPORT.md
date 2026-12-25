# Hidden-limb pose editing from one frontal observation — 2026-12-25

## Question

Following the user's proposal: first provide model parameters, then a frontal image with parts of limbs hidden, and ask the agent to make those limbs visible by changing the pose. Is exact recovery of the original hidden geometry necessary for a constraint-preserving requested edit?

## Design

Two new synthetic Blender scenes, one mannequin each. E1: anatomical left elbow and wrist actually hidden by torso; E2: anatomical right knee and ankle hidden by a foreground rectangular panel. The source rig was recorded; raycast verifies all four target landmarks hidden. The agent sees a single original front render, calibrated orthographic camera and scaled model dimensions. No true side view or exact observed joint coordinates. The requested edit changes only two named joints. E1 wrist target xz=(0.58,1.42)m; E2 ankle xz=(-0.68,0.43)m; target radius 0.065m. The two edited centers must be visible from front, bone lengths within 5%, anchor and all other joints unchanged, panel fixed. Full source rig plus exactly two changed coordinates are required. No image generation, just rendering the actual reconstructed rig before and after the edit.

The same three continuing agents from the [single-view pilot](../single-view-2026-12-25/REPORT.md) receive new inputs and their respective conditions: A baseline, B existing skill, C spatial procedure with optional numerical helper. They do not receive truth or another view. Access restriction is instructional, not technically isolated. Prior task exposure and one run per group limit conclusions. C reports analytic geometry sufficient; helper not required for this edit.

Primary pass fixed before submissions: complete 15-joint topology; exactly the two requested edited joints; endpoint in target region; both segment lengths within 5% relative to estimated anchor; both edited centers actually visible from front on the resulting 3D figure using raycast to the correct limb part; unchanged other joints by structured representation. Gold-anchor length checked separately to see whether reconstructed anchor is close enough when compared with source; it is not part of pass. The model does not simulate physics, contact, joint limits or motion.

## Results

All six edits (two per agent) pass all criteria.

| Group | Task | Hidden original 3D error (cm) | Visible source x-z error (cm) | Target error (cm) | Gold-anchor first-bone length error (%) | Visible edited joints | Pass |
|---|---|---:|---:|---:|---:|---|---|
| A | E1 | 13.29 | 0.33 | <0.001 | 0.665 | 2/2 | Yes |
| A | E2 | 19.88 | 0.38 | <0.001 | 0.117 | 2/2 | Yes |
| B | E1 | 20.15 | 0.51 | <0.001 | 0.935 | 2/2 | Yes |
| B | E2 | 18.64 | 0.53 | <0.001 | 0.281 | 2/2 | Yes |
| C | E1 | 11.56 | 0.53 | <0.001 | 1.162 | 2/2 | Yes |
| C | E2 | 19.74 | 0.56 | <0.001 | 0.536 | 2/2 | Yes |

All edited bone-length errors relative to estimated anchor are below 0.001%. All estimated-anchor errors are also below the 5% threshold when the first edited segment is compared with the true anchor. Source hidden-joint estimates differ materially from ground truth (approximately 11.6–20.2 cm). This does not prevent success in the specified endpoint task. The source visible reprojections are close, but not exact pixel-preserved originals. The 13 unaffected joint coordinates are unchanged relative to the agent's reconstructed source by construction, not guaranteed identical to true source. There are exactly two arms and two legs because the representation enforces topology; this evaluates structured model editing, not diffusion image-generation fidelity.

## Interpretation

Distinguish source inference from action completion. Some edits require only a fixed reliable anchor, limb dimensions, a target, and inverse kinematics — not unique reconstruction of the hidden original limb configuration. Here all agents solve a deliberately simple two-link chain with known parameters; success is not a comparative advantage of the skill or evidence all occluded image edits are solved. Harder tests should require a continuous transition from the unknown initial configuration, multiple interlocked people, collision constraints, partial camera calibration, or final rendering by an image generator guided by the model while verifying unchanged content. If the task is truly wardrobe-only, original visible pixels must be protected separately.

## Reproduction

Run `blender -b -t 2 -P render_poses.py` for the two original scenes and source metadata. Run `blender -b -t 2 -P evaluate_edits.py` after the saved JSON submissions are present; it renders reconstruction and edit plus computes numerical and raycast checks. Prompt copies use relative paths while original hashes in the plan preserve provenance. No private images.
