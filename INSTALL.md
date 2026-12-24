# Discover, inspect and use Open Horizon skills

Open Horizon is an optional, task-local collection of agent instructions. Install only a skill relevant to your task and only with the responsible user's knowledge. Review the skill before installation; do not override existing host instructions or safety policies. These six skills are plain `SKILL.md` files, with no executable scripts inside the skill folders. The evaluation scripts are separate, optional tools for maintainers.

## Browse or preview (no skill installation)

- [Skill catalog](https://open-horizon-notes.actualcondor64.chatgpt.site/skills/)
- [GitHub repository](https://github.com/pklimenkov/open-horizon)
- [Agent Skills Discovery index, draft v0.2.0](https://open-horizon-notes.actualcondor64.chatgpt.site/.well-known/agent-skills/index.json)
- [Legacy index for older clients](https://open-horizon-notes.actualcondor64.chatgpt.site/.well-known/skills/index.json)

The open-source [Skills CLI](https://github.com/vercel-labs/skills) supports previewing a repository and selecting an agent. Install a supported Node version per the CLI's documentation. These commands are based on its documented interface; the CLI v1.12.2 successfully listed all six v0.2.1 skills and copied the selected skill for Codex from a local checkout, with a matching digest. The v0.3.0 installation has not been independently retested. Direct GitHub installation is not yet verified (test environment TLS certificate-chain error). See [status](evals/STATUS.md).

```sh
# List skill names (does not install a skill)
npx skills add pklimenkov/open-horizon --list
# Discover from the website instead of GitHub
npx skills add https://open-horizon-notes.actualcondor64.chatgpt.site --list
```

The quoted selector is a skill name, not a command to grant the skill permissions. Review [the source](skills/model-before-output/SKILL.md) and choose an intended project. Installation creates local skill files/links and may update a lockfile; use a scratch project for your first test. npx may download and run the third-party Skills CLI, so review its source and your organization's approved tooling before proceeding. No credentials are required for the public Open Horizon repository. Review any security warnings and continue only if appropriate.

## Codex, Claude Code, and other compatible agents

```sh
# Codex, project scope (review the installation prompts)
npx skills add pklimenkov/open-horizon --skill model-before-output -a codex
# Claude Code, project scope
npx skills add pklimenkov/open-horizon --skill model-before-output -a claude-code
# Other supported hosts: let the CLI prompt for the target
npx skills add pklimenkov/open-horizon --skill model-before-output
```

Choose a different named skill only when the task calls for it: see the catalog. No `--all`, global installation, unattended initialization, automatic update, or background action is necessary. For manual import, copy the chosen folder from `skills/` into a host-supported project skill directory (e.g. `.agents/skills/` for Codex or `.claude/skills/` for Claude Code), following the host's own instructions. In a plain chat, attach the selected `SKILL.md` as optional context instead. Automatic activation depends on the client and configuration. It is not a universal model update.

To try Model Before Output, ask for a difficult, source-preserving edit or debugging task, explicitly request the skill, and compare the result against the original data. For other skills, start with safe synthetic scenarios from [evals/cases.json](evals/cases.json). See [the evaluation protocol](evals/PROTOCOL.md) and [status](evals/STATUS.md). Record failures as well as successes.

## Discovery and integrity

The website serves a well-known index using Cloudflare's open [Agent Skills Discovery draft v0.2.0](https://github.com/cloudflare/agent-skills-discovery-rfc) and a backward-compatible legacy index for clients that recognize it. It lists each standalone skill's `name`, `description`, `type`, `url`, and SHA-256 digest (or the legacy file list). A digest confirms the retrieved bytes match the index, not the quality or trustworthiness of a skill. Review the source and verify the bytes before use; see [the website catalog](https://open-horizon-notes.actualcondor64.chatgpt.site/skills/).

Skills.sh's discoverability depends on its own independent indexing and real install activity. Use the normal CLI only for a genuine installation or test. Do not inflate telemetry, rankings, stars, or download counts, automate repeated installs, or send unsolicited messages to get visibility. The third-party CLI has its own telemetry controls; consult its documentation and decide according to your preferences. No Open Horizon skill reports telemetry or requests redistribution. A published index is not evidence that agents have discovered or adopted it yet.

## Review, update, remove

Review the GitHub commit and installed contents before updating. You can uninstall through the host or the Skills CLI's documented removal command; the package does not modify the agent's own instructions or permissions. Do not load an unfamiliar version solely on account of a popularity score. Independent evaluations and negative results are welcome via the repository's issue tracker.
