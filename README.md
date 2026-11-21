# murnana-codex-plugin

murnana が個人利用を目的として管理する Codex プラグインマーケットプレイスです。元の Claude Code マーケットプレイスのスキルを Codex 向けに移植しています。

> 個人用途のプラグインです。動作保証はありません。

## マーケットプレイスの追加とプラグインのインストール

Codex CLI から、この GitHub リポジトリにあるマーケットプレイスを追加します。`--sparse` を使うと、マーケットプレイス定義だけを取得できます。

```sh
codex plugin marketplace add https://github.com/murnana/murnana-codex-plugin.git --sparse .agents/plugins
```

登録できたことを確認します。

```sh
codex plugin marketplace list
```

次に Codex Desktop の Plugins Directory を開き、`murnana Codex Plugins` を選んで、使いたいプラグインを個別にインストールしてください。マーケットプレイスを更新する場合は次を実行します。

```sh
codex plugin marketplace upgrade murnana-codex-plugin
```

プラグインの追加・インストール方法の詳細は、[Codex のプラグインガイド](https://developers.openai.com/plugins/build/plugins)を参照してください。

## プラグイン

| プラグイン | 内容 |
|---|---|
| `murnana-unreal-engine` | Unreal Engine knowledges |
| `murnana-git` | Git workflow helpers |
| `murnana-github` | GitHub workflow helpers |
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

## 移植に関する注意

- Claude Code 固有の `allowed-tools` と `.lsp.json` は Codex 用形式へそのまま移せないため含めていません。大きな Git ファイルを検出する処理は Codex の `PreToolUse` プラグインフックに置き換えています。
- `murnana-github` のフックは Codex Desktop のプラグイン設定から有効化し、フック定義を信頼すると動作します。Codex が Bash 経由で実行する commit が対象です。
- 言語プラグインのレビュー担当・テストケース作成担当は既存の各 `review` / `test-case` スキルへ接続する呼び出し口として収録し、Unity 規約チェッカーは独立スキルに変換しています。
