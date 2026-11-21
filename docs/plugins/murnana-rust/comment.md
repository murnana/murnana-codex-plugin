# comment

Write, review or clean up Rust code comments (rustdoc comments for the API, Why-not comments in implementations). Not for commit messages or prose docs.

Use this skill by describing the task in the conversation and providing any target paths, scope, or preferences that are not already clear. Codex loads the workflow from [`SKILL.md`](../../../plugins/murnana-rust/skills/comment/SKILL.md).

## Workflow

- Hard rules
- 変更したコメント
- 提案(未適用)
- コミットメッセージ案(Why)
- 確認できなかった点(質問)
- 検証結果

## Supporting files

- [`references/comment-placement.md`](../../../plugins/murnana-rust/skills/comment/references/comment-placement.md)
- [`references/rustdoc.md`](../../../plugins/murnana-rust/skills/comment/references/rustdoc.md)
- [`scripts/rust_comments.py`](../../../plugins/murnana-rust/skills/comment/scripts/rust_comments.py)

Keep the instructions in the source skill as the authority; this page is a user-facing summary.
