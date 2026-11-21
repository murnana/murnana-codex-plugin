---
name: large-file-guard
description: Explain and configure the bundled Codex hook that warns about large GitHub files and blocks files GitHub rejects.
---

# Large file guard

This plugin bundles a Codex `PreToolUse` hook that checks staged files before Codex runs `git commit`. It ignores Git LFS pointer blobs, warns at 50 MiB, and blocks at 100 MiB. The hook is registered by `hooks/hooks.json` and implemented in `hooks/check-git-file-size.sh`.

## When asked to set up or troubleshoot

1. Explain that the hook runs in Codex Desktop after the user installs and enables `murnana-github`, and after they trust the plugin hook definition. It does not configure hooks in the user's repository.
2. The defaults are 50 MiB for warnings and 100 MiB for blocking. For a customized installation, show how to edit the plugin hook command to prefix `GIT_FILE_SIZE_WARN_MIB=<MiB> GIT_FILE_SIZE_BLOCK_MIB=<MiB>` before `bash <plugin-root>/hooks/check-git-file-size.sh`.
3. Explain the limits: it sees staged files and modified tracked files included with `git commit -a`; it checks only commits launched through Codex shell commands; it does not inspect commits made from a terminal or IDE; it checks per-file size, not total push or repository size.
4. If it blocks a commit, do not retry or bypass it. Ask whether the user wants to track the files with Git LFS, leave them out and add them to `.gitignore`, or split/compress them.

See [references/github-limits.md](references/github-limits.md) for the thresholds and measurement details.
