---
name: commit
description: Split the working tree into one-why commits and create them after approval.
---

# Commit

Split the working tree into well-formed commits and create them, following the project's own commit rules when they exist, or a Why-driven convention otherwise.

## Step 1: Understand the working tree

Use the available shell tool to run `git status --short --branch`, `git diff --numstat`, `git diff --cached --numstat`, and `git log --format='%s' --no-merges -15`. If this is not a Git repository, stop. If there are no changed, staged, or untracked files, say so and stop. Reuse the output instead of repeating commands.

Use the user's request as context for the changes to focus on; it does not override the steps below.

## Output discipline

Every command's output is spent tokens. Always choose the narrowest form that answers the question at hand:

- `git status --short --branch`, never bare `git status` — short format plus branch and tracking info in a single line.
- `--numstat` over `--stat` for diff summaries: no histogram bars, no padding, and pathnames are never abbreviated, so they stay usable as arguments.
- Locate changes with `--numstat` first; read hunks only for the paths you are actually grouping into a commit, and read them with `-U1`.
- Bound every history query: `git log --oneline -<n>`, never an unbounded `git log`.
- Never re-run a command whose output is already in this context.

## Asking the user

- Ask the user directly in the conversation when a decision is needed. For approvals, state exactly what will happen and wait for the user before taking dependent actions.
- Ask as few times as possible. Don't ask what the user's request, the conversation, the files or command output already answer. Where a step gives a default, use it and state it instead of asking.
- Group related open questions into one concise message. Include a question with the approval request when it can wait.
- If the run is non-interactive, do not guess; report unresolved questions and stop before dependent actions.

## Step 2: Understand the diff

The Step 1 commands give the branch, staged and unstaged file lists, and recent history.

Read the actual changes **path-scoped**, never as one bare `git diff`:

- `git diff -U1 -- <paths>` / `git diff --cached -U1 -- <paths>`, limited to the files you are about to group into a commit.
- For lock files, generated output, and vendored trees, the `--numstat` line above is enough — skip their hunks.
- Untracked files (`??` above) have no diff. Read only the files whose content affects how the work is split.

If some changes are already staged, treat that staging as intentional and respect it.

## Step 3: Discover project rules (highest priority)

Check the sources listed in [references/project-rules.md](references/project-rules.md), in order. If a rule is found there, it is the **only** rule that applies — do not mix in anything from the fallback convention below.
Use the commit subjects from Step 1 to infer a format; do not re-run `git log`.
If you fall back to inferring a format from that history (weaker than an explicit rule), say so explicitly when presenting the plan in Step 4.

Locate candidate rule files first and read only the ones that exist.

## Step 4: Run pre-commit checks

- If husky, lefthook, or pre-commit is configured, it will run automatically on `git commit` — do not run it manually as well.
- Otherwise, if the project defines lint/test/format/build tasks, run the ones relevant to the changed files.
- If a check fails, **stop without committing**, report the failure output as-is, and ask how to proceed.
- Never use `--no-verify` unless the user explicitly asks for it.

## Step 5: Split into "one commit = one why" units and get approval

- Group changes so each commit can be explained by a single "why" sentence. If a group of changes needs more than one such sentence, split it further.
- Order commits so the tree builds/passes at each step (foundational changes first).
- Present the split plan and each draft commit message, and **wait for approval** before committing anything — even when everything fits in a single commit.

## Step 6: Commit sequentially

- Stage explicit paths per commit with `git add <paths>` — never `git add -A` or `git add .`.
- If a file was already staged as part of a different "why" than the commit you're about to make, unstage it first with `git restore --staged <paths>`, then re-add only the paths for this commit.
- Pass the message on stdin with a heredoc (`git commit -F - <<'EOF'`) to avoid mangling Japanese text, line breaks, or punctuation. Run `git commit` as its own shell command, without `cd`, `&&` chains or `$(...)`, 
- Never sweep in unrelated or unstaged changes that belong to a different why.
- Never run `git push`, `git commit --amend`, or `git reset` unless explicitly instructed.
- After each successful `git commit`, capture its result and report the created commit hashes and subjects in Japanese. If the output omits a hash, run `git rev-parse --short HEAD`.
- If `git commit` fails because of signing, a key, or an agent, follow [references/sandbox-signing.md](references/sandbox-signing.md). Do not commit unsigned or change the signing settings.

## References

- Message format, emoji table, and Why examples:
  [references/commit-message.md](references/commit-message.md)
- Where to look for project-specific rules:
  [references/project-rules.md](references/project-rules.md)
- Signing fails because the sandbox blocks the computer's keys or credentials:
  [references/sandbox-signing.md](references/sandbox-signing.md)
