# When commit signing fails

A signing failure can come from Git configuration, a missing key or agent, or a sandbox that cannot reach credentials on the host. Do not assume the cause from the error alone.

## Recognize it

Look for messages mentioning signing, a key, an agent, or pinentry, such as `gpg failed to sign the data`, `No secret key`, or `agent refused operation`. If needed, inspect the read-only settings with `git config --get commit.gpgsign`, `git config --get gpg.format`, `git config --get gpg.ssh.program`, and `git config --get user.signingkey`.

## What to do

- Stop the commit attempt and report the error. Do not disable signing, change Git settings, or retry with reduced sandbox protections.
- Explain that Codex may need permission to run the commit with access to the configured signing agent. Ask the user to approve the normal Codex permission request if they want to retry.
- Retry only after the user approves. Use the same staged changes and signing configuration.
