# スタック内のプルリクエスト文面

GitHubのスタックに含まれる各プルリクエストのタイトルと本文を作成し、`gh pr edit`で反映します。

会話で依頼内容を伝え、まだ明確でない場合は対象パス、範囲、希望も指定してください。Codexは[`SKILL.md`](../../../plugins/murnana-github/skills/stack-pr-message/SKILL.md)から手順を読み込みます。

## 手順概要

- 承認済みのタイトルは、シェル文字列への展開ではなく、`gh pr edit` のリテラル引数として渡します。
- 注意点
- 参考資料

## 関連資料

- [`references/stack-message.md`](../../../plugins/murnana-github/skills/stack-pr-message/references/stack-message.md)

詳細な手順は元のスキルを正とし、このページでは利用者向けに概要を説明します。
