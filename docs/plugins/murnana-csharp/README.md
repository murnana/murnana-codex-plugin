# murnana-csharp

C#の開発を手伝うセット(Roslyn公式言語サーバーの接続、コードコメントとXMLドキュメントコメントを書く・見直すスキル、コードレビューとテストケースを書くスキルとサブエージェント)

## インストール

マーケットプレイスの追加方法とプラグインのインストール方法は、リポジトリーの[README](../../../README.md)を参照してください。

## 収録スキル

| スキル | 概要 | 詳細 |
|---|---|---|
| `code-reviewer` | Run the review workflow for the current language using the code-reviewer entry point. | [code-reviewer.md](code-reviewer.md) |
| `comment` | Write, review or clean up C# code comments (XML documentation comments (///) for the API, Why-not comments in implementations). Not for commit messages or prose docs. | [comment.md](comment.md) |
| `review` | Review C# code, including naming-only checks and pasted snippets, for bugs, memory and resource leaks, project-rule violations and names (judged by the project's rule, else the language developer's convention), reporting without editing. Not for writing comments or commit messages. | [review.md](review.md) |
| `test-case` | Write, add or review C# unit tests (xUnit, NUnit, MSTest), one behavior per test, each seen failing once. Not for running an existing suite, fixing production code, or CI setup. | [test-case.md](test-case.md) |
| `test-case-writer` | Run the test-case workflow for the current language using the test-case-writer entry point. | [test-case-writer.md](test-case-writer.md) |

## 構成

プラグインの設定は `plugin.json`、各スキルの手順は `skills/<skill-name>/SKILL.md` にあります。スキル固有の補足資料やスクリプトは、それぞれの `references/` と `scripts/` に置きます。

## 更新

このプラグインの変更時は、関連するスキルの説明をこの `docs/plugins/` 以下のページにも反映してください。バージョン更新と確認手順は [CONTRIBUTING.md](../../../CONTRIBUTING.md) に従います。
