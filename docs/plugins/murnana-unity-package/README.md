# murnana-unity-package

Helpers for maintaining Unity Package Manager (UPM) packages (CHANGELOG, etc.)

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `changelog-write` | Write or update the CHANGELOG.md of a Unity Package Manager (UPM) package (a folder whose package.json has a reverse-domain name such as com.company.pkg), or cut its release and bump the version in package.json. Use for UPM package changelogs, release notes and releases. Not for npm packages or Codex plugins, a Unity project's bundleVersion, or Packages/manifest.json. | [changelog-write.md](changelog-write.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
