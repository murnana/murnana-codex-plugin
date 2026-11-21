# murnana-codex-plugin

murnana が個人利用を目的として管理する Codex プラグインマーケットプレイスです。元の Claude Code マーケットプレイスのスキルを Codex 向けに移植しています。

> 個人用途のプラグインです。動作保証はありません。

## マーケットプレイスの利用

Codex のプラグイン画面から `.claude-plugin/marketplace.json` をマーケットプレイスとして選択してください。この互換パスのほか、Codex 標準の `.agents/plugins/marketplace.json` に移すこともできます。CLI では次のように追加できます。

```sh
codex plugin marketplace add https://github.com/murnana/murnana-codex-plugin.git --sparse .claude-plugin
```

## プラグイン

| プラグイン | 内容 |
|---|---|
| `murnana-unreal-engine` | Unreal Engine knowledges |
| `murnana-git` | Git workflow helpers |
| `murnana-github` | GitHub workflow helpers |
| `murnana-agent-config` | Helpers for authoring Claude Code configuration (rules, skills, subagents, etc.) |
| `murnana-tech-docs` | Helpers for writing technical documents (CHANGELOG, etc.) |
| `murnana-unity-package` | Helpers for maintaining Unity Package Manager (UPM) packages (CHANGELOG, etc.) |
| `murnana-unity` | Helpers for working with the Unity Editor (launch a project on a chosen platform, check work against Unity's terms, etc.) |
| `murnana-cpp` | C++開発用ツールキット(コードコメントとDoxygenドキュメントコメントを書く・見直すスキル、コードレビューとテストケースを書くスキルとサブエージェント) |
| `murnana-csharp` | C#の開発を手伝うセット(Roslyn公式言語サーバーの接続、コードコメントとXMLドキュメントコメントを書く・見直すスキル、コードレビューとテストケースを書くスキルとサブエージェント) |
| `murnana-java` | Java開発用ツールキット(コードコメントとJavadocを書く・見直すスキル、コードレビューとテストケースを書くスキルとサブエージェント) |
| `murnana-kotlin` | Kotlin のコードを書くためのツールキット(KDoc とコードコメントを書くスキル、コードレビューとテストケースを書くスキルとサブエージェント) |
| `murnana-python` | Python開発用ツールキット(コードコメントとdocstringを書く・見直すスキル、コードレビューとテストケースを書くスキルとサブエージェント) |
| `murnana-rust` | Rust 開発の補助セット(コードコメントとドキュメントコメントを書くスキル、コードレビューとテストケースを書くスキルとサブエージェント) |
| `murnana-swift` | Swift開発用ツールキット(コードコメント・DocCドキュメントコメントを書くスキル、コードレビューとテストケースを書くスキルとサブエージェント) |
| `murnana-typescript` | TypeScript開発用ツールキット(コードコメントとTSDocを書く・見直すスキル、コードレビューとテストケースを書くスキルとサブエージェント) |
| `unity-ariadne` | Unityプロジェクトの依存関係グラフ(SQLite)をMCPで照会するプラグイン。事前に ariadne をインストールし、analyze で graph.db を作成してください |

## 移植に関する注意

- Claude Code 固有の `allowed-tools` と `.lsp.json` は Codex 用形式へそのまま移せないため含めていません。大きな Git ファイルを検出する処理は Codex の `PreToolUse` プラグインフックに置き換えています。
- `murnana-github` のフックは Codex Desktop のプラグイン設定から有効化し、フック定義を信頼すると動作します。Codex が Bash 経由で実行する commit が対象です。
- 言語プラグインのレビュー担当・テストケース作成担当は既存の各 `review` / `test-case` スキルへ接続する呼び出し口として収録し、Unity 規約チェッカーは独立スキルに変換しています。
- `unity-ariadne` は元リポジトリの固定コミットを参照します。
