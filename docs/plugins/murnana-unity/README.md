# murnana-unity

Helpers for working with the Unity Editor (launch a project on a chosen platform, check work against Unity's terms, etc.)

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `launch` | Launches a Unity project in the Unity Editor on a chosen platform, and saves the first platform given as the project default. | [launch.md](launch.md) |
| `terms-checker` | Read-only check of a Unity-related tool, plugin, skill, UPM package or project against Unity's current legal terms (Terms of Service, Editor terms, trademark and package guidelines, docs license), reporting risks with clause citations. Use when asked whether something violates Unity's terms, or before publishing a tool that names Unity, drives the Editor/CLI/Hub, fetches Unity docs or ships Unity content. | [terms-checker.md](terms-checker.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
