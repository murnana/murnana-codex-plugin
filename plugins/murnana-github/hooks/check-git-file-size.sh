#!/bin/bash
# Codex PreToolUse hook: check files staged for a pending git commit.
# GitHub warns at 50 MiB and rejects pushes containing a file over 100 MiB.
# Override thresholds with GIT_FILE_SIZE_WARN_MIB / GIT_FILE_SIZE_BLOCK_MIB.
set -u

warn_mib=${GIT_FILE_SIZE_WARN_MIB:-50}
block_mib=${GIT_FILE_SIZE_BLOCK_MIB:-100}
[[ $warn_mib =~ ^[1-9][0-9]*$ ]] || warn_mib=50
[[ $block_mib =~ ^[1-9][0-9]*$ ]] || block_mib=100
warn_bytes=$((warn_mib * 1048576))
block_bytes=$((block_mib * 1048576))

command=$(jq -r '.tool_input.command // empty')
printf '%s\n' "$command" | grep -Eq '(^|[;&|(]|[[:space:]])git[[:space:]]+(-[Cc][[:space:]]+[^[:space:]]+[[:space:]]+)*commit([[:space:]]|$)' || exit 0
git rev-parse --git-dir >/dev/null 2>&1 || exit 0

blocked=""
warned=""
fmt_mib() { awk -v b="$1" 'BEGIN { printf "%.1f MiB", b / 1048576 }'; }
record() {
  if [ "$2" -ge "$block_bytes" ]; then
    blocked="${blocked}  - $1 ($(fmt_mib "$2"))\n"
  elif [ "$2" -ge "$warn_bytes" ]; then
    warned="${warned}  - $1 ($(fmt_mib "$2"))\n"
  fi
}

while IFS= read -r -d '' path; do
  size=$(git cat-file -s ":$path" 2>/dev/null) || continue
  record "$path" "$size"
done < <(git diff --cached --name-only -z --diff-filter=ACMR 2>/dev/null)

if printf '%s\n' "$command" | grep -Eq '(^|[[:space:]])(--all|-[A-Za-z]*a[A-Za-z]*)([[:space:]]|$)'; then
  while IFS= read -r -d '' path; do
    [ -f "$path" ] || continue
    filter=$(git check-attr filter -- "$path" 2>/dev/null | sed 's/.*: //')
    [ "$filter" = "lfs" ] && continue
    size=$(wc -c < "$path" | tr -d '[:space:]')
    record "$path" "$size"
  done < <(git diff --name-only -z --diff-filter=ACMR 2>/dev/null)
fi

if [ -n "$blocked" ]; then
  reason="git commit blocked: these files are ${block_mib} MiB or larger and not stored in Git LFS.\n${blocked}Ask the user whether to track them with Git LFS, leave them out and add them to .gitignore, or split/compress them."
  jq -n --arg reason "$reason" '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:$reason}}'
  exit 0
fi

if [ -n "$warned" ]; then
  message="Large files in this commit (GitHub warns above ${warn_mib} MiB and rejects above ${block_mib} MiB):\n${warned}Tell the user before committing."
  jq -n --arg message "$message" '{hookSpecificOutput:{hookEventName:"PreToolUse",additionalContext:$message}}'
fi
