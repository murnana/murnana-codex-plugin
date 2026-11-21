# murnana-unity-package

Unity Package Manager（UPM）パッケージの管理（CHANGELOGなど）を支援するツールです。

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `changelog-write` | Unity Package Manager（UPM）パッケージ（`package.json`に`com.company.pkg`のような逆ドメイン形式の名前を持つフォルダー）の`CHANGELOG.md`を作成・更新します。または、リリースを準備して`package.json`のバージョンを更新します。UPMパッケージの変更履歴、リリースノート、リリースに使います。npmパッケージ、Codexプラグイン、Unityプロジェクトの`bundleVersion`、`Packages/manifest.json`は対象外です。 | [changelog-write.md](changelog-write.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
