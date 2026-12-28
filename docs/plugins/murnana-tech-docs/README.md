# murnana-tech-docs

技術文書（CHANGELOGなど）の作成を支援するツールです。

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `changelog-write` | 最新のKeep a Changelogに沿って`CHANGELOG.md`を作成・更新します。依頼に応じてリリース用の節も作成します。 | [changelog-write.md](changelog-write.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
