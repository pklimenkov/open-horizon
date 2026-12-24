# Evaluation status — 2026-12-24

## Technical checks, not performance evidence

| Check | Result | Scope |
|---|---|---|
| `python3 validate.py` | Passed | Six skill frontmatters; 12 synthetic cases and their criteria; scoring implementation self-tests |
| Skill integrity | SHA-256 digests in the public discovery index | Byte identity for the published skill files, not behavioral effectiveness |
| GitHub v0.2.0 publication | 16 expected blobs matched exactly | Public commit `fafc528e5b09b218229a307a5f5d50ee2048aab0` |
| Comparative baseline vs. skill trials | Not yet run | No observations in the template; no comparative efficacy or safety claim |
| Skills CLI 1.12.2, local project | Passed | `--list` found all six skills; project-scope `model-before-output` installed for Codex with matching SHA-256; telemetry disabled |
| Skills CLI from GitHub URL | Not verified | Clone failed with a TLS certificate-chain error in the test environment; local package test passed |

The skill texts and synthetic cases are unchanged from v0.2.0. The v0.2.1 release improves discovery, documentation, and the evaluation contribution process.

## How to contribute real observations

Use [the protocol](PROTOCOL.md) and the [results template](results.template.json). Run fresh baseline and skill conversations with identical model and tool settings. Randomize the order and blind the reviewer when possible. A failure on one boundary case may matter more than an improved average; include it in the report. Record versions, missing observations, cost and uncertainty. Provide only authorized, anonymized or synthetic material. Submit aggregated scores or a short reproducible report through the [GitHub issue tracker](https://github.com/pklimenkov/open-horizon/issues).

A useful negative result is a contribution. Do not treat this repository as proof of model quality or of the project's philosophical premises.
