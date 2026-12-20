# Installation by agent

The least ambiguous route is to use the portable `skills/proof-cv/` directory or let the installer create the local discovery paths. Host-specific commands below are included as documented integration paths; run the validation command for your installed host before relying on it.

## Codex / Agent Skills

1. Clone the repository and open the repository root as your Codex project.
2. The repository includes `.agents/skills/proof-cv/` as a relative symlink to `skills/proof-cv/`. Alternatively, run `./setup.sh` to create the local skill discovery path.
3. Ask Codex to review a CV or explicitly select/invoke `proof-cv` if your client exposes the skill picker.
4. For portable plugin packaging, inspect root `plugin.json`; the optional `.codex-plugin/plugin.json` is a compatibility overlay.

## Claude Code

From the repository root:

```bash
claude plugin validate .
claude --plugin-dir .
```

In the launched session, invoke `/proof-cv:proof-cv` if the host exposes the skill as a plugin command. For a standalone project skill instead, `./setup.sh` places it in `.claude/skills/proof-cv/`.

## Cursor

Open the repository as a project. The `.cursor-plugin/plugin.json` and `skills/proof-cv/SKILL.md` are included as the integration package. Cursor's plugin and marketplace conventions can change; use the current Cursor plugin documentation and validate the install in your own Cursor version. The repository's CI only checks manifest JSON and referenced skill paths.

## Gemini CLI

From the repository root, use the extension link command for local development:

```bash
gemini extensions link .
gemini extensions list
```

The extension manifest points to `GEMINI.md` as context and packages the `skills/` directory. Restart the CLI if your installed version requires it after extension changes.

## OpenCode and other Agent Skills clients

Use the portable `skills/proof-cv/` directory and consult the host's current skill discovery path. `AGENTS.md` is project guidance, not an OpenCode plugin. This repository does not claim to provide an executable OpenCode extension.

## Clean-install test checklist

- Start from a fresh clone or extracted archive.
- Confirm the skill folder and its `SKILL.md`, `subskills/`, `references/`, `templates/` and `examples/` exist.
- Run `python scripts/validate_repo.py` and `pytest -q`.
- Run the vendor's own validator where available (for example, `claude plugin validate .`).
- Confirm the skill appears in the host's skill/plugin listing.
- Test positive, negative, incomplete-input and evidence-conflict cases using [the quality rubric](../evals/quality-rubric.md).
- Do not infer successful installation from static manifest checks alone.
