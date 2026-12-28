# murnana-github

GitHubでの作業を支援するツールです。

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `large-file-guard` | 同梱のCodexフックについて説明し、設定を支援します。このフックはGitHub上で大きなファイルに警告し、GitHubが受け付けないファイルをブロックします。 | [large-file-guard.md](large-file-guard.md) |
| `pr-create` | 現在のブランチをプッシュし、承認後にプルリクエスト（またはスタック形式のプルリクエスト）を作成します。 | [pr-create.md](pr-create.md) |
| `stack-create` | `gh stack`を使って、GitHubのスタック形式のプルリクエストを作成します。 | [stack-create.md](stack-create.md) |
| `stack-pr-message` | GitHubのスタックに含まれる各プルリクエストのタイトルと本文を作成し、`gh pr edit`で反映します。 | [stack-pr-message.md](stack-pr-message.md) |
| `stack-rebase` | `gh stack rebase`または`sync`を使ってGitHubのスタックを順にリベースし、競合を解決してプッシュします。 | [stack-rebase.md](stack-rebase.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

PRのタイトルは、シェル文字列に展開せず `gh` のリテラル引数として渡します。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
