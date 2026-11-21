# comment

Write, review or clean up C++ code comments (Doxygen doc comments for the API, Why-not comments in implementations). Not for commit messages or prose docs.

Use this skill by describing the task in the conversation and providing any target paths, scope, or preferences that are not already clear. Codex loads the workflow from [`SKILL.md`](../../../plugins/murnana-cpp/skills/comment/SKILL.md).

## Workflow

- Hard rules
- 変更したコメント
- 提案(未適用)
- コミットメッセージ案(Why)
- 確認できなかった点(質問)
- 検証結果
- Gotchas

## Supporting files

- [`references/doxygen.md`](../../../plugins/murnana-cpp/skills/comment/references/doxygen.md)
- [`references/project-rules.md`](../../../plugins/murnana-cpp/skills/comment/references/project-rules.md)
- [`references/what-goes-where.md`](../../../plugins/murnana-cpp/skills/comment/references/what-goes-where.md)
- [`scripts/check_comments.py`](../../../plugins/murnana-cpp/skills/comment/scripts/check_comments.py)
- [`scripts/cpp_comments.py`](../../../plugins/murnana-cpp/skills/comment/scripts/cpp_comments.py)

Keep the instructions in the source skill as the authority; this page is a user-facing summary.
