# EnvAI: Grok, DeepSeek and Gemini room adapters

Prepared as an upstream contribution for [EnvAI](https://github.com/Rubilax84/envai),
on top of the experimental rooms patch. Upstream base:
`14265c9f8566a0b6624df727abc8e9b5f3a5b96a` (0.46.0).

## Apply

On a clean checkout of that revision, use **one** of these options:

* Apply `experimental-rooms-with-api.patch` for both changes at once.
* If `experimental-rooms.patch` is already applied, apply only
  `api-room-adapters.patch`.

```sh
git apply --check /path/to/experimental-rooms-with-api.patch
git apply /path/to/experimental-rooms-with-api.patch
cargo fmt --all --check
cargo test --locked --lib room
cargo test --locked --test room
cargo build --locked
```

These files are a staged contribution, not a merged upstream PR.
The upstream branch could not be created without write permission. Once the
maintainer grants access (or an accessible fork exists), open a PR against
the then-current upstream revision after rebasing if necessary.

## Start a synthetic room

Provide API keys via your usual secret-management environment: `XAI_API_KEY`,
`DEEPSEEK_API_KEY`, `GEMINI_API_KEY`. Never include keys in topics, logs,
prompts, shell commands or the repository. Replace the three model placeholders
with currently accessible text/chat models. They are deliberately explicit:
the exact requested model is stored in the room setup and shown in its log.

```sh
envai room open symbiosis1 --experiment --rounds 3 \
    --member "Grok=grok:MODEL_ID" \
    --member "DeepSeek=deepseek:MODEL_ID" \
    --member "Gemini=gemini:MODEL_ID" \
    --topic "In a synthetic scenario, three communities share limited water. Propose a fair, verifiable allocation that adapts to a drought and preserves room to disagree. Identify assumptions and failure cases."
envai room start symbiosis1 --allow-api
envai room show symbiosis1
envai room decision symbiosis1
```

The same roster can include existing `claude`, `codex` and `agy` seats.
For initial experiments prefer text-only tasks with synthetic inputs and
objective checks, rotate the first speaker/summary author, record dropouts as
incomplete runs, and compare with independent baseline responses. The first
round is hidden via the room protocol; this is not a security sandbox around
CLI agents that can read the disk.

API seats are text-only; they cannot use files, browsing or tools. They get
the visible room context at each turn, use the same floor/stance/summary
protocol, and have one paid request per scheduled turn. The client sends a
4096-token output limit parameter (provider-specific accounting), a 128 KiB
context limit, and respects turn timeouts. No automatic application-level
retries; malformed/failed responses are not invented. Provider budgets and
account access must be configured separately. No dollar cap is guaranteed.
Use the official endpoints documented in `docs/room.md`. Real provider calls
have not been made or charged in this development environment.

API worker subprocesses receive only their own key in the environment.
Existing CLI agents' final commands have the three API key variables removed
for mixed rooms, but existing CLI preflight helpers inherit the launching
environment. Treat local executables as trusted, and do not rely on same-user
process separation as a secret-security boundary.

## Validation

- Independent mock-provider replies from three concurrent seats completed
  two rounds (six turns and a summary), with the opening answers hidden until
  all seats finished the first round, despite every seat declaring agreement.
- Request construction, fixed endpoints, explicit model IDs, compatibility
  with old CLI room JSON, malformed responses, output bounds, and preflight
  opt-in/credential checks covered by tests. Credentials in tests are fake.
- Final focused test run: 212 tests matching `room` passed (no failures).
- Rust formatting and Clippy (library and binaries) passed.
- 35 room CLI/MCP integration tests passed on Linux; the macOS-only dashboard
  integration target ran zero tests here.
- The broader exploratory library run had 2082 passed, 1 ignored, and 3
  failures: a CLI display-name regression corrected and re-tested in the
  focused run, and two unrelated scan tests unable to bind Unix sockets
  (Operation not permitted in this environment). The entire library suite
  was not re-run after the display-name fix.
- Sequential patch application and the combined patch checked against the
  pinned base; reconstructed changed files matched the working tree exactly.
- No live model behavior or symbiosis result is claimed.

Origin: Open Horizon research initiative, Pavel Klimenkov and AI
collaborator; proposed contribution under EnvAI's MIT license.
