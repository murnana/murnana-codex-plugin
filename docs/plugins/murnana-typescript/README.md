# murnana-typescript

TypeScript開発用ツールキット（コードコメントとTSDocを書く・見直すスキル、コードレビューとテストケースを作成するスキル、サブエージェント）

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `code-reviewer` | この言語向けのコードレビュー手順を実行します。 | [code-reviewer.md](code-reviewer.md) |
| `comment` | TypeScriptのコードコメントを作成・レビュー・整理します。APIにはTSDocを使い、実装には理由を説明するコメントを追加します。コミットメッセージや一般文書は対象外です。 | [comment.md](comment.md) |
| `review` | TypeScriptコードをレビューし、命名だけの確認や貼り付けられたコード片にも対応します。バグ、メモリやリソースのリーク、プロジェクト規則への違反、命名（プロジェクト規則があればそれに従い、なければ言語の慣習に照らす）を調べ、コードは変更せずに報告します。コメントやコミットメッセージの作成は対象外です。 | [review.md](review.md) |
| `test-case` | TypeScriptの単体テスト（Vitest、Jest、node:test）を作成・追加・レビューします。1つのテストで1つの振る舞いを確認し、各テストが一度は失敗することを確かめます。既存テスト一式の実行、製品コードの修正、CIの設定は対象外です。 | [test-case.md](test-case.md) |
| `test-case-writer` | この言語向けのテストケース作成手順を実行します。 | [test-case-writer.md](test-case-writer.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
