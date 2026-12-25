# EnvAI: experimental rooms — proposed upstream PR

Target repository: https://github.com/Rubilax84/envai

Upstream base: 14265c9f8566a0b6624df727abc8e9b5f3a5b96a (envai v0.46.0).

Status: prepared contribution, not an opened upstream pull request. The
upstream repository denied branch creation; the GitHub connector does not
expose a fork operation. This branch stores the patch until write access or
an accessible fork is available.

## Proposed change

Add opt-in `envai room open NAME --experiment`. The first-round transcript
is withheld at the room MCP interface, then revealed; rounds continue to
the configured budget regardless of consensus, unless fewer than two
members remain. The final summary must preserve disagreement and cite
changes. Existing room defaults and serialized setups are unchanged.

Member order remains explicit via `--member`, allowing balanced order
across repeated trials. The initial implementation does not add provider
adapters, change sandbox semantics, or provide a new statistical benchmark.

## Validation

- Verified official envai 0.46.0 release installation and room creation.
- 142 existing room-module tests passed.
- 34 room CLI/MCP integration tests passed, including a new three-member
  test of opening-message blinding, late joins, read/wait/post, fixed-round
  completion and summary.
- Rust formatting and patch application checked.
- The integration tests use stand-ins, not live third-party models. No
  claim of improved reasoning or independent model efficacy is made.
- The transcript is still on disk; MCP blinding is not a security
  boundary. Use synthetic data, isolate logs and scoring references, and
  record dropouts as incomplete trials.

## Apply to upstream or a fork

```sh
git clone https://github.com/Rubilax84/envai.git
cd envai
git switch -c open-horizon/experiment-rooms
git apply --check /path/to/experimental-rooms.patch
git apply /path/to/experimental-rooms.patch
cargo fmt --all --check
cargo test --locked --lib core::room::
cargo test --locked --test room
```

With a built candidate, the experiment can be opened in an isolated
directory using `envai room open compare --experiment --rounds 3
--member A=claude --member B=codex --member C=agy --topic "A synthetic
task with a checkable answer"`. Run `envai room start compare` only with
authorized participating accounts and consent to send the test data to
the listed model providers.

Origin: Open Horizon research initiative, Pavel Klimenkov and AI
collaborator. The patch follows EnvAI's MIT license.
