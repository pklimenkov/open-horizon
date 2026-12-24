---
name: model-before-output
description: Build and verify an explicit structural model before producing a complex result. Use for preserving structure during edits, repeated errors or inconsistent generations, debugging, multi-object spatial reasoning, data reconciliation, causal or conceptual analysis, and tasks with strict invariants. Use when asked for the "model before output", "structure first", or "сначала модель" method. Avoid unnecessary overhead for straightforward tasks.
---

# Model Before Output

Treat the requested artifact as the output of a model, not as the model itself. If a method repeatedly violates an important invariant, stop sampling the same method and change how the task is represented.

## Workflow

1. **Anchor to the source.** Identify the authoritative original/current version and the exact requested change. Preserve unaffected details. Keep prior unsuccessful outputs as diagnostic evidence, not automatically as new ground truth. Respect access, versioning, and higher-priority instructions.
2. **Make structure explicit.** Identify entities, identities, part-to-whole relationships, states, dependencies, constraints, and invariants. Distinguish observed facts from inferred or unknown values. Write down what success must preserve and what is allowed to change.
3. **Choose a testable intermediate representation.** Use the simplest sufficient model: independent object IDs, typed data, geometry or a kinematic graph, a state machine, a causal diagram, a ledger, a small executable simulation, or a falsifiable hypothesis. Favor deterministic operations and exact constraints where possible; use probabilistic methods for actual uncertainty and creative tasks. Do not equate an attractive illustration with an actual model.
4. **Fit to evidence.** Map the representation back to the original observations. Check consistency in another view, test case, boundary condition, or independent calculation. Identify underdetermined parts and mark assumptions, ranges, and alternative explanations. Do not treat an approximation as reality or certainty.
5. **Produce the requested change.** Apply it to the correct entities or layer, using the authoritative source plus the validated model. If the production tool only takes soft guidance (e.g. reference images), provide the model as guidance, not a promise of enforcement. Isolate unchanged content wherever supported.
6. **Verify the final artifact independently.** Use a compact check record for important invariants: source/version, invariant, representation or test, observed evidence, and PASS / FAIL / UNKNOWN. UNKNOWN is not a pass. Test the important invariants and requested changes against the original and the model. Compare counts, identities, dimensions, topology, semantics, data or behavior as appropriate. Do not claim checks that were not performed. Report relevant remaining errors, assumptions and decisions.
7. **Learn from failure.** If the same structural error recurs, pause. Locate the failure in the representation, evidence, tool interface, constraints, or verification. Change that layer, then repeat from the authoritative source. Do not propagate accidental artifacts through iterative edits. If the tool cannot enforce a necessary constraint or evidence is insufficient, stop repeating the same operation; report the missing evidence, unsupported requirement, or safer alternative.

## Examples

- Image editing: keep the original photograph; map individual objects and visible vs occluded parts. For a complex human pose, fit separate fixed-topology 3D skeletons with consistent bone lengths to visible landmarks and validate alternative projections. Provide the original plus the geometric guide for wardrobe-only editing; inspect the result for unwanted geometry changes. A single picture may not uniquely determine depth; use a local mask and compare unchanged pixels when that is sufficient instead of forcing a full 3D reconstruction.
- Coding: reproduce an intermittent error from source inputs and establish the state machine, data invariant and minimal failing test. Fix the cause rather than masking successive symptoms; run regression and edge-case tests.
- Data reconciliation: define canonical keys, units, dates and join cardinalities; validate source totals and duplicates before transforming or visualizing. Check the output against independent totals.
- Social reasoning: represent people as decision-makers with uncertain preferences and states, not interchangeable objects to optimize; verify factual claims and respect consent.
- Reasoning: state premises, value judgments, uncertainty and competing hypotheses; make predictions, look for counterexamples and compare evidence. Keep a useful model revisable rather than identifying it with reality.

Use only as much structure as improves reliability. When a straightforward operation already preserves the invariants, complete it directly. Never invent evidence, conceal unresolved uncertainty, or impose a preferred worldview on the user.
