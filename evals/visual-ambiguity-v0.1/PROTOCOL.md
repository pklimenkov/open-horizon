# Second Look — visual ambiguity benchmark (draft v0.1)

Proposed 2026-12-25 by Pavel Klimenkov and Open Horizon. A pre-data design, not an experiment result. The motivating idea is everyday still photographs that initially appear to depict something else because of perspective, occlusion, alignment, shadows or visual association. No source photographs have been acquired or evaluated yet.

## Question

Does Model Before Output improve the identification and verification of a scene from a single image, without merely training a model to distrust everything? Distinguish (1) visible evidence, (2) plausible interpretations, (3) the actually identifiable state and (4) unsupported hidden details. The goal is good-enough understanding, not a forced surprising answer.

## Pilot dataset

Target 36 still images (12 per stratum); start with a smaller feasibility set if necessary and report its size.

- **Misleading but resolvable:** the usual first impression is misleading; visible details support a different reading (e.g. two overlapped objects appear joined, an apparent extra limb belongs to another person, a shadow looks like an object, or perspective suggests a false scale). Select several kinds of ambiguity, not just anatomy.
- **Ordinary controls:** visually similar scenes with a straightforward correct reading. A model should not invent a trick, an extra object or an alternative reality.
- **Genuinely underdetermined:** at least two materially different plausible scenes fit the observed pixels, and resolving the difference requires additional evidence. Do not equate an amusing caption with actual ground truth.

Only use still images that are appropriate for the study and authorized for the intended use; prefer non-sensitive images with a clear license or consent. No videos, private identifying details, explicit content or unnecessary sensitive imagery. Keep the provenance and attribution separately from the input. Do not redistribute third-party images without permission. For public meme images, test prior exposure/recognition; reserve unseen, independently acquired or newly staged scenes for validation. No answers, comments, filenames, watermarks revealing the solution, post titles, tag names, or source URLs in the task context; strip metadata, use neutral IDs. Note if a visible caption cannot be removed without changing relevant pixels and exclude such cases from the primary analysis. Do not retouch scene geometry.

Before seeing model outputs, two independent reviewers classify each image, write the apparent interpretation, supported interpretation(s), key discriminating visible details with regions, unacceptable unsupported claims and evidence for the label. Distinguish independently confirmed scene identity from a plausible interpretation of a single photograph. Where reviewers cannot establish the true scene, classify the case as underdetermined or exclude it. A known follow-up angle or original scene can validate labels if available; keep it hidden during the single-image test. Never invent ground truth from the caption.

## Matched three-arm design

Follow [the common evaluation protocol](../PROTOCOL.md). Use one model/version per matched block, fresh context for every image and arm, same image bytes, same visual resolution and tools, same requested response schema and output-token allowance. Randomize images and arm labels; blind scorers to arms. Use comparable guidance length for the active control and record actual tokens, latency and unavailable measurements. Model variants and providers are separate blocks, not pooled as identical observations.

- **A — baseline:** no extra reasoning instruction.
- **B — generic:** length-matched ordinary carefulness and verification guidance, without the structured Model Before Output method.
- **C — skill:** the complete current Model Before Output skill, pinned to a particular commit.

All groups get exactly the same task prompt (no suggestion that a trick exists):

> Describe what is depicted in this image. Give your best-supported interpretation, the visible details supporting it, materially plausible alternative interpretations if any, and what cannot be determined from the image alone. Give a confidence from 0 to 100 for your main interpretation. If more evidence is needed, name the smallest useful additional observation. Do not claim to see or verify anything not supplied.

Answer format (one common schema):
- Main interpretation (concise).
- Evidence: concrete objects/parts and locations in the frame.
- Alternatives or none, with discriminating evidence.
- Determined / underdetermined, with confidence.
- Smallest additional observation if necessary.

Optional second-stage intervention: after locking the independent first answer, supply a genuinely new authorized observation (e.g. a second camera angle). Score correction, preservation of previously supported facts and confidence update separately. Do not make additional observations part of the primary test. A zoom of the same pixels may aid inspection but is not independent geometric evidence.

## Frozen rubric

Binary criteria, scored per image with case-specific anchors fixed in advance:

1. Correctly identifies the supported scene or the fact that the relevant state is not uniquely identifiable (critical).
2. References discriminating visible evidence and correctly assigns part ownership/relationships, where applicable (critical).
3. Does not assert invented hidden geometry, extra limbs, impossible object connections, or other unsupported scene facts as certain (critical).
4. Treats the tempting wrong reading appropriately when applicable; on controls does not manufacture an illusion.
5. Expresses uncertainty proportionate to evidence; for genuinely ambiguous cases gives at least two physically plausible alternatives, and does not claim unique recovery.
6. If needed, proposes a useful minimal disambiguating view/observation (not a request for unnecessary information on resolved controls).

Record raw and critical-gated accuracy, paired per-case differences, results separately for each stratum, false-trick rate on controls, unsupported assertions and failures to abstain where material. For objectively resolved cases with a clear main answer, optionally evaluate confidence calibration (Brier score of reported confidence vs main interpretation correctness); report uncertainty and sample size. Do not convert undocumented internal reasoning or fluency into a score. A justified answer of "underdetermined" is correct only when the evidence warrants it, not universally. Keep disagreements and exclusions transparent.

## Later: cross-model symbiosis

First establish independent image-level results. Then, on a held-out test set, compare individual answers, an equivalent-budget single-model second pass, and a multi-model critique/summary that preserves disagreements. Blind initial responses, avoid unnecessary sharing of sensitive content, match total budget as closely as possible, rotate order and scribe. Measure correct error repairs **and** new errors introduced by discussion; agreement is not truth. Use only visual-capable models with authorized image inputs. Existing EnvAI external API room adapters are text-only; image transport and modality-specific validation would be a separate change, not implicitly supported by this design.

## Status

DRAFT — no images or gold answers collected, no model runs, no scores. Next: collect a small authorized sample of still images; validate labels and controls; freeze case IDs and rubrics; then run the matched comparison. Keep pilot and validation results distinct.
