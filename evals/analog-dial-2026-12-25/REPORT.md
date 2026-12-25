# Analog dial generation — 2026-12-25

## Question

Can a model-first image generation workflow preserve instrument semantics and calibrated geometry? This follows the Open Horizon spatial reasoning pilots, but removes single-view latent-state ambiguity. The requested reading uniquely determines needle direction given the specified dial.

## Protocol

See [TASK.md](TASK.md) and [PLAN.md](PLAN.md), fixed before generation. All arms received the same task: one three-panel overhead product-style image, same analog bathroom scale, three needle readings (101, 73, 116 kg). Print 0–150 kg over a clockwise 300° arc from 7 to 5 o'clock, 151 integer tick marks and 16 labeled multiples of ten. Expected angles from upward vertical: 52°, −4°, 82°. Each arm was run once by one continuing agent from earlier Open Horizon pilots; A and B each made one imagegen call, no retry or selection. C rendered directly.

- A: direct text-to-image with an unusually detailed [prompt](A/prompt.txt), including explicit angles, all label positions and ticks (strong rather than minimal baseline).
- B: [Model Before Output skill](skill.md), exact geometric [source model](B/model.json) and [guide construction](B/guide.py), one reference-conditioned imagegen call using [its prompt](B/prompt.txt). No editing or retries. 
- C: deterministic [procedural renderer](C/render.py) with one canonical tick table and shared dial face, changing only the needle angle. Product-style illustration, not a photograph. [Metadata](C/metadata.json) records exact geometry and pixel verification.

## Results

Compact image previews (not the full-resolution measurement inputs): [A](A/preview.jpg), [B](B/preview.jpg), [C](C/preview.jpg), and [B geometric reference](B/guide-preview.jpg).

| Arm | 101 target | 73 target | 116 target | Mean absolute angular reading error | Passed |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 102.526 | 70.202 | 114.005 | 2.107 kg | 0/3 |
| B | 100.992 | 72.997 | 115.795 | 0.072 kg | 3/3 |
| C | 100.899 | 72.892 | 115.991 | 0.073 kg | 3/3 |

Readings above are **equivalent readings under the requested calibration**, not the reading of a malformed printed scale. Pixel angles are independently estimated from red needle masks and manually selected center landmarks; [raster audit](raster_audit.py), [measurements](measurements.json), [scorer](score.py), [scores](scores.json). The primary pass requires absolute angle error ≤1° (0.5 kg equivalent), local and global scale validity and one needle. To operationalize the full-scale test at pixel resolution, during evaluation we selected (not preregistered) a raster scan for 151 visible dark tick intervals on a fitted ellipse and a maximum 1° deviation from the ideal angular grid, plus visual checks of 16 labels and order. The detected count is an image-processing estimate (radii and threshold selected from visible dial geometry). The angle measurement is approximate at pixel resolution.

**A:** all three outputs have a convincing product-photo appearance, ordered labels and qualitatively similar dials. The audit detects **161** runs instead of 151 on every dial and its endpoint angles/sweep and label spacing are distorted. The needles stop short of the scale. Extrapolating their rays, the first is near the first dash after 100 on its *own distorted scale*, the second near 70–71, the third near 114. A globally valid exact reading cannot be assigned from the invalid tick layout. All fail angular accuracy too. 

**B:** all three outputs show one pointer, all 16 ordered labels, 151 ticks, blank sector. Independent raster maximum tick-grid deviations approximately 0.32°, 0.32°, 0.39°. B agent's separate polar-profile [verification](B/verification.json) also detects all 151 fine/major marks and 16 long marks, and estimates needle readings 101.024, 72.964, 115.809 kg. Minor generated distortion persists, but below pilot tolerance. 96.6% lower mean absolute raster angle error than A, in this run.

**C:** model angles and all 151 tick coordinates exactly correct by construction; observed ~0.07 kg equivalent mean is rasterization and measuring precision, not a source-model error. Raster detection 151 ticks each, max grid deviation ~0.225°. C renderer verifies shared base outside the needles. C is a deterministic control, not a test of photographic imagegen.

## Interpretation

This is evidence that a validated, task-relevant intermediate **visual model can transfer exact structure to a soft generative renderer** in at least this case. Detailed instructions alone were insufficient here, despite correctly computed angles in A's prompt. The model turns the request from simultaneously inventing a calibrated dial and placing a needle into preserving known geometry while changing appearance. B preserves the functional semantics within tolerance, not literal pixel identity. C shows a deterministic alternative when exact invariants matter more than photographic fidelity.

Unlike the earlier occluded-limb cases, this task is identifiable: no missing fact about the source geometry is needed given the specification. It isolates execution / constraint preservation instead of depth inference. Separate semantic correctness (the indicated number), scale topology (151 ticks, labels), metric correctness (angle), and appearance.

## Limits and next step

One agent and one triptych per arm, three correlated readings, continued agents (not independent or blind), no claim of statistical superiority or general imagegen guarantee. A and B share one imagegen call budget but B uses a computed visual guide as additional input; C also changes tool. We compare workflows, not isolated causal effects of the skill as a prompt. A/B were identically specified, but actual prompts differ. Pixel equivalence errors near 0.07 kg should not be used to rank B vs C. The evaluator was not blind. Full-resolution raw outputs and source files were retained in the companion experiment archive; repository includes reproducibility code and compact previews. A future benchmark should randomize dial orientations, ranges, nonlinear scales, unknown readings and exact relative edits, multiple independent agents/calls, and add an intermediate arm with computed text only under standardized prompts (A here already used computed angles).

