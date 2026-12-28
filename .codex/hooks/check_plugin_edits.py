#!/usr/bin/env python3
"""Run repository checks after Codex edits plugin or catalog files."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / ".github/scripts/check_plugins.py"
WATCHED_PATHS = (
    "plugins/",
    ".agents/plugins/marketplace.json",
    "docs/plugins/",
    "README.md",
)


def main() -> int:
    """Check the plugin catalog when the edited patch mentions watched files."""
    try:
        event: dict[str, Any] = json.load(sys.stdin)
    except (json.JSONDecodeError, OSError):
        return 0

    tool_input = event.get("tool_input")
    if not isinstance(tool_input, dict):
        return 0
    edit = "\n".join(str(value) for value in tool_input.values() if isinstance(value, str))
    if not any(path in edit for path in WATCHED_PATHS):
        return 0

    result = subprocess.run(
        [sys.executable, str(CHECKER)],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        return 0

    details = (result.stderr + result.stdout).strip()
    print("Codex plugin validation found issues after the edit:", file=sys.stderr)
    if details:
        print(details, file=sys.stderr)
    print("Fix the reported issues, then continue.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
