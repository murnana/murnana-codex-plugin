# When `gh` is unavailable

## Step 1: Confirm the diagnosis

If `gh` is installed but `gh auth status` reports an authentication or credential-store error, first consider whether the current Codex sandbox cannot access host credentials; see [sandbox-credentials.md](sandbox-credentials.md).

Report the exact error. If `gh` itself is missing, report that the shell could not find the command.

## Step 2: Ask before changing the environment

Ask the user whether to install the `gh` CLI, use an already configured GitHub MCP server, or stop. Do not install tools or change MCP configuration without explicit consent.

## Step 3a: If the user chooses to install `gh`

Point them to the official installation instructions for their platform and run an installation only after they explicitly approve it:

- macOS: <https://github.com/cli/cli/blob/trunk/docs/install_macos.md>
- Windows: <https://github.com/cli/cli/blob/trunk/docs/install_windows.md>
- Linux: <https://github.com/cli/cli/blob/trunk/docs/install_linux.md>

After installation, run `gh auth status` and continue the skill from its first step.

## Step 3b: If the user chooses a GitHub MCP server

Use the GitHub MCP integration if it is already available in the Codex session. Map the required GitHub CLI operations to the available MCP tools (for example, pull request creation, pull request lookup, and repository lookup). Tool names vary by server version, so inspect available tools at runtime. If no server is configured, explain that setup is needed and wait for the user's approval before changing MCP configuration.
