# プルリクエストの作成

現在のブランチをプッシュし、承認後にプルリクエスト（またはスタック形式のプルリクエスト）を作成します。

会話で依頼内容を伝え、まだ明確でない場合は対象パス、範囲、希望も指定してください。Codexは[`SKILL.md`](../../../plugins/murnana-github/skills/pr-create/SKILL.md)から手順を読み込みます。

## 手順概要

- 承認済みのタイトルは、シェル文字列への展開ではなく、`gh` のリテラル引数として渡します。
- 参考資料

## 関連資料

- [`references/gh-fallback-mcp.md`](../../../plugins/murnana-github/skills/pr-create/references/gh-fallback-mcp.md)
- [`references/pr-message.md`](../../../plugins/murnana-github/skills/pr-create/references/pr-message.md)
- [`references/pr-template-discovery.md`](../../../plugins/murnana-github/skills/pr-create/references/pr-template-discovery.md)
- [`references/project-rules.md`](../../../plugins/murnana-github/skills/pr-create/references/project-rules.md)
- [`references/sandbox-credentials.md`](../../../plugins/murnana-github/skills/pr-create/references/sandbox-credentials.md)
- [`references/stack-mode.md`](../../../plugins/murnana-github/skills/pr-create/references/stack-mode.md)

詳細な手順は元のスキルを正とし、このページでは利用者向けに概要を説明します。
