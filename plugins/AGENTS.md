# Plugin package guidance

These instructions apply to every package under `plugins/`.

## Codex skills

- A skill is a directory containing `SKILL.md`; keep its frontmatter to `name` and `description`, then write the workflow in the body.
- Write instructions for Codex: use the current user's request as input, ask follow-up questions in the conversation when needed, and use capabilities actually available in the active session.
- Do not rely on a specific tool alias or invocation syntax. Describe what Codex should do using capabilities available in the current session, and treat the user's message as the input.
- Keep `SKILL.md` focused on the task flow. Put substantial explanations and reference material in sibling `references/` files and link to them relatively.
- Find scripts by resolving their path relative to the loaded skill or plugin files; `PLUGIN_ROOT` is available to plugin hooks, not necessarily to skill instructions.
- Preserve approval gates for consequential or irreversible actions. A skill should explain the decision the user needs to make and wait for the user's answer before proceeding.

## Documentation

- Keep a plugin overview in `docs/plugins/<plugin-name>/README.md`.
- Keep a page named `docs/plugins/<plugin-name>/<skill-name>.md` for each skill. Describe its purpose, Codex usage, major steps, and the rationale for non-obvious behavior.
- Link to the source `SKILL.md` and its references instead of duplicating full instructions.
