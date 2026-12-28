# When GitHub credentials are unavailable

An authentication error may mean credentials are missing or expired, or that the current Codex sandbox cannot access the host credential store, HTTPS credential helper, or SSH agent. Do not assume which cause applies.

## Recognize it

- `gh auth status` reports no login, a keychain or keyring error, or an invalid token while `gh` is installed.
- `gh pr create`, `gh repo view`, or `gh stack submit` reports an authentication error.
- `git push` reports missing HTTPS credentials or an SSH key/agent error.

## What to do

- Stop and report the command output. Do not switch remotes, run `gh auth login`, change credential settings, or retry with reduced sandbox protections.
- Explain that Codex may need permission to run the command with access to the host credentials. Ask the user to approve the normal Codex permission request if they want to retry.
- Offer the configured GitHub MCP tools as an alternative when available ([fallback steps](gh-fallback-mcp.md)).
- Retry only after the user approves, then resume from the failed step.
