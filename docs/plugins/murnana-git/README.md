# murnana-git

Gitの作業を支援するツールです。

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `commit` | 作業ツリーの変更を理由ごとにコミットへ分け、承認後に作成します。 | [commit.md](commit.md) |
| `gitignore` | murnana/gitignoreのテンプレートを使って`.gitignore`を作成・更新します。後から更新できるよう、各テンプレートを管理用マーカーで囲みます。 | [gitignore.md](gitignore.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
