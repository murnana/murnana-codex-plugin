# murnana-unity

Unity Editorでの作業（指定プラットフォームでのプロジェクト起動、Unityの規約への適合確認など）を支援するツールです。

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `launch` | 指定したプラットフォームでUnity Editorからプロジェクトを起動し、最初に指定されたプラットフォームをプロジェクトの既定値として保存します。 | [launch.md](launch.md) |
| `terms-checker` | Unity関連のツール、プラグイン、スキル、UPMパッケージ、プロジェクトが、Unityの現行規約（利用規約、Editorの規約、商標・パッケージのガイドライン、ドキュメントライセンス）に適合するか読み取り専用で確認し、条項を引用してリスクを報告します。Unityの規約違反にあたるか尋ねられた場合や、Unityに言及するツール、Editor・CLI・Hubを操作するツール、Unityのドキュメントを取得するツール、Unityコンテンツを同梱するツールを公開する前に使います。 | [terms-checker.md](terms-checker.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
