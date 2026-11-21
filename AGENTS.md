# Repository guidance

This repository publishes Codex plugins from `main`. The local marketplace is `.agents/plugins/marketplace.json`; each package lives under `plugins/<plugin-name>/` and uses the Codex plugin format.

## Branch and release rules

- Send feature and bug-fix pull requests to `develop`. Do not bump plugin versions on those branches.
- Release from `develop` to `main`. Increase the version in each changed plugin's `plugin.json` in the release pull request.
- After release, merge `main` back to `develop` so released versions remain in sync.
- Keep commit titles in the Japanese gitmoji format described in `CONTRIBUTING.md`.

## Plugin changes

- Use Codex skills in `skills/<skill-name>/SKILL.md`. Keep the frontmatter to the Agent Skills `name` and `description` fields; do not carry Claude Code-only invocation, tool-allowlist, or hook metadata into it.
- Describe procedures in terms of the user's request and capabilities available in the current Codex session. Do not assume Claude Code tools, slash commands, environment variables, or settings paths.
- When a skill or its behavior changes, update the matching page in `docs/plugins/<plugin-name>/` and that plugin's `README.md`. Update the root `README.md` when the marketplace list or user-facing plugin summary changes.
- Use relative links for bundled `references/` and `scripts/`. Do not copy a dependency on another plugin into a standalone package.
- Check copied or adapted third-party material and update the package's `THIRD_PARTY_NOTICES.md` when needed.

## Validation

- Run `python3 .github/scripts/check_plugins.py` while developing a plugin change. It checks the marketplace, manifests, skills, docs, and README inventory.
- Pull requests to `develop` and `main` run the same catalog checks. The release branch `main` also requires a version increase for each changed existing plugin.
- Project hooks in `.codex/hooks.json` provide feedback after Codex edits plugin files. Review and trust them in Codex before relying on them; the GitHub Action remains the pull-request check.
- Automated checks validate structure and version movement. Review the SemVer increment and behavior in Codex Desktop manually.
