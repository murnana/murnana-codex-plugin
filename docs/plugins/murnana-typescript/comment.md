# comment

Write, review or clean up TypeScript code comments (TSDoc doc comments for the API, Why-not comments in implementations). Not for commit messages or prose docs.

Use this skill by describing the task in the conversation and providing any target paths, scope, or preferences that are not already clear. Codex loads the workflow from [`SKILL.md`](../../../plugins/murnana-typescript/skills/comment/SKILL.md).

## Workflow

- Hard rules
- 変更したコメント
- 提案(未適用)
- コミットメッセージ案(Why)
- 確認できなかった点(質問)
- 検証結果

## Supporting files

- [`references/comment-routing.md`](../../../plugins/murnana-typescript/skills/comment/references/comment-routing.md)
- [`references/declaration-reference.md`](../../../plugins/murnana-typescript/skills/comment/references/declaration-reference.md)
- [`references/lsp.md`](../../../plugins/murnana-typescript/skills/comment/references/lsp.md)
- [`references/tsdoc.md`](../../../plugins/murnana-typescript/skills/comment/references/tsdoc.md)
- [`scripts/ts_comments.py`](../../../plugins/murnana-typescript/skills/comment/scripts/ts_comments.py)

Keep the instructions in the source skill as the authority; this page is a user-facing summary.
