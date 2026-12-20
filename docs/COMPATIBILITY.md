# Agent compatibility and validation status

Proof CV separates the portable skill from host-specific packaging. The source of truth is `skills/proof-cv/SKILL.md` plus its `subskills/` and `references/`.

## Supported packaging paths

| Host / format | Repository path | What is actually present | Validation performed here |
|---|---|---|---|
| Agent Skills-compatible clients | `skills/proof-cv/` | Standard `SKILL.md`, references and subskills | Frontmatter, path and internal-reference checks |
| OpenAI Agent Plugins / Codex | root `plugin.json`, `.codex-plugin/plugin.json`, `.agents/skills/` | Portable plugin manifest plus compatibility overlay and local skill path | JSON parsing, local install smoke test; not a live Codex client test |
| Claude Code | `.claude-plugin/plugin.json`, `skills/`, `.claude/skills/` | Plugin manifest, packaged skill and standalone project skill path | JSON parsing and local path checks; run `claude plugin validate .` when Claude Code is installed |
| Cursor | `.cursor-plugin/plugin.json`, `skills/` | Plugin descriptor and portable skill folder | JSON parsing only; no live Cursor installation test |
| Gemini CLI | `gemini-extension.json`, `GEMINI.md`, `skills/` | Extension manifest, context file and skill package | JSON parsing and path checks; no live Gemini CLI install test |
| OpenCode | `.opencode/README.md`, `AGENTS.md`, `skills/` | Portable skill and project guidance | Static path check only; not an executable OpenCode plugin |

## Deliberately not claimed

There are no vendor manifests for Kimi, Devin, Hermes or Muse in this revision. A portable skill may still be adapted manually where a host supports the Agent Skills format, but no compatibility claim is made without a documented packaging path and a real installation test.

The generic skill is instruction-driven. It does not bundle an MCP server, telemetry, background updater, external account connection or automatic submission action.

## Validation references

- [Agent Skills specification](https://openagentskills.dev/docs/specification): skill directory and `SKILL.md` metadata.
- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins): portable root `plugin.json`, `skills/` and optional Codex compatibility manifest.
- [OpenAI skill building and evaluation](https://developers.openai.com/plugins/build/skills): representative direct, indirect, incomplete, negative and edge-case activation tests.
- [Claude Code plugin creation](https://code.claude.com/docs/en/plugins/create): `.claude-plugin/plugin.json`, root `skills/` directory and `claude plugin validate`.
- [Gemini CLI extension reference](https://geminicli.com/docs/extensions/reference/): root `gemini-extension.json` and extension structure.
- [Cursor plugins repository conventions](https://github.com/cursor/plugins): marketplace and per-plugin manifest structure.

These documents evolve. Recheck the current host specification before publishing or claiming marketplace approval.
