# murnana-github

GitHub workflow helpers

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `large-file-guard` | Explain and configure the bundled Codex hook that warns about large GitHub files and blocks files GitHub rejects. | [large-file-guard.md](large-file-guard.md) |
| `pr-create` | Push the current branch and create a pull request (or stacked PRs) after approval. | [pr-create.md](pr-create.md) |
| `stack-create` | Create a stack of pull requests (GitHub Stacked PRs) with gh stack | [stack-create.md](stack-create.md) |
| `stack-pr-message` | Write titles and bodies for every PR in a GitHub stack and apply them with gh pr edit | [stack-pr-message.md](stack-pr-message.md) |
| `stack-rebase` | Cascade-rebase a GitHub stack with gh stack rebase / sync, resolve conflicts, and push | [stack-rebase.md](stack-rebase.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
