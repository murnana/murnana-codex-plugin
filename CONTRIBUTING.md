# CONTRIBUTING

このリポジトリーの開発フローをまとめます。プラグインは Codex のプラグイン形式で管理します。

> このリポジトリーは個人利用を目的としており、動作保証はありません。

## 貢献について

- Issue や Pull Request は歓迎しますが、取り入れるかどうかはメンテナーが判断します。必ず取り入れるとは限りません。
- 返信や対応の期限は約束できません。取り入れない場合は、理由を短く書いて閉じることがあります。
- 大きな変更は、先に Issue で相談してください。
- 貢献された内容は、このリポジトリーと同じ [0BSD](LICENSE) で公開されるものとして扱います。
- Pull Request は `develop` に向けてください。ブランチ運用は下の「ブランチ運用」に従います。

## ブランチ運用

| ブランチ | 役割 |
|---|---|
| `main` | 公開状態。マーケットプレイスの各プラグインは `main` から配布されます |
| `develop` | 開発の統合先。リリース前の変更が集まります |
| `feature/*` | 機能追加・変更・ドキュメント更新用。`develop` から切ります |
| `bugfix/*` | バグ修正用。`develop` から切ります |
| `hotfix/*` | リリース済みの `main` の緊急修正用。`main` から切ります |

ブランチ名は `<種別>/<topic>` で、topic は英小文字とハイフンで短く書きます（例: `feature/unity-launch`）。

`main` と `develop` には直接コミットしません。

### hotfix

リリース済みの内容に緊急の問題があるときだけ使います。

1. `main` から `hotfix/<topic>` を切って修正し、変更したプラグインのパッチバージョンを同じ PR で上げます（`plugins/<plugin-name>/plugin.json`）。
2. マーケットプレイス定義とプラグインの JSON を検証し、`main` 向けに PR を作ってマージします。
3. 修正とバージョン更新が失われないよう、すぐに `main` を `develop` にマージします。

## コミットメッセージ

[`murnana-git` の `commit` スキル](plugins/murnana-git/skills/commit/SKILL.md)に準じます。スキルが更新されたときは、このセクションも合わせて直します。

- 先頭に gitmoji（GitHub の絵文字コード）を付けた短い題名（約 50 字）を日本語で書きます。例: `:memo: Codexのマーケットプレイス追加手順を記載`
- 本文は任意ですが、題名と差分だけでは理由が分からないときは必須です。何をしたか（How）ではなく、なぜ必要だったか（Why）を書きます。
- 1 コミットは 1 つの理由にまとめます。理由を説明するのに複数の文が要るときは分けます。
- よく使う gitmoji: `:sparkles:` 機能追加、`:bug:` バグ修正、`:recycle:` リファクタリング、`:memo:` ドキュメント、`:fire:` 削除、`:wrench:` 設定、`:bookmark:` バージョン更新。全一覧は[コミットメッセージのルール](plugins/murnana-git/skills/commit/references/commit-message.md)を参照してください。

## プルリクエストのメッセージ

[`murnana-github` の `pr-create` スキル](plugins/murnana-github/skills/pr-create/SKILL.md)に準じます。スキルが更新されたときは、このセクションも合わせて直します。

- 向き先は、`feature/*` と `bugfix/*` が `develop`、リリースと `hotfix/*` が `main` です。
- PR テンプレートがあればそれを使います。なければ、先頭に gitmoji を付けた短い題名（約 50 字、日本語）と、本文の「なぜ」「影響範囲」「デバッグ方法」の 3 節を書きます。
- 影響範囲には具体的なファイルや利用者を書き、デバッグ方法には実行するコマンドや確認の手順を書きます。差分の言い換えは書きません。
- 本文は一時ファイル（`.git/PR_BODY.md`）に書き出してから、`gh pr create --body-file <path>` で渡します。

## 開発の流れ

1. `develop` ブランチを確認します（`git fetch origin develop`）。ない場合は、最新の `main` から `develop` を作成します。
2. `develop` から `feature/<topic>` または `bugfix/<topic>` を切ります。
3. プラグインのスキルや MCP 設定を変更したら、同じプラグインの `plugin.json` と `docs/plugins/<plugin-name>/` の概要・該当スキルの説明も更新します。マーケットプレイスへの追加・削除や紹介文の変更に応じて、ルートの `README.md` と `.agents/plugins/marketplace.json` も更新します。この段階ではプラグインのバージョンを上げません。
4. `develop` 向けに PR を作り、マージします。

マーケットプレイスと変更したプラグインの JSON は、次のように構文を確認できます。

```sh
python3 -m json.tool .agents/plugins/marketplace.json >/dev/null
python3 -m json.tool plugins/<plugin-name>/plugin.json >/dev/null
```

Pull Request を `develop` または `main` に向けると、GitHub Actions の `Check plugins` がマーケットプレイスと全プラグインの JSON、ローカルプラグインの参照先、スキルの基本 frontmatter、README のプラグイン一覧を確認します。また、`develop` 向け PR で既存プラグインのバージョンが変わっていないことと、`main` 向けリリース PR で変更した既存プラグインのバージョンが上がっていることも確認します。

ローカルでは `python3 .github/scripts/check_plugins.py` を実行して同じ構造チェックを行えます。Codex のプロジェクトフックはプラグイン関連ファイルの編集後にチェック結果を返します。`.codex/` が信頼済みのプロジェクトとして扱われ、フックを確認・信頼している場合に限り実行されます。

このチェックはバージョン番号が変更内容に対して適切か、Codex Desktop で意図どおり動くかまでは判断しません。リリース PR では SemVer の上げ幅を確認し、開発 PR では引き続きローカルマーケットプレイスから動作を確認してください。

ローカルで動作を確認する場合は、このリポジトリーをローカルマーケットプレイスとして追加します。

```sh
codex plugin marketplace add .
```

その後 Codex Desktop の Plugins Directory からこのマーケットプレイスを選び、対象のプラグインをインストールして確認します。ローカルマーケットプレイスの追加・インストールについては [README.md](README.md) も参照してください。

## リリースの流れ

`develop` から `main` へのマージ PR（リリース PR）で、変更のあったプラグインのバージョンを上げます。

1. 変更のあったプラグインを調べます: `git diff --name-only origin/main...origin/develop -- plugins/`
2. 該当プラグインの `plugins/<plugin-name>/plugin.json` の `version` を上げます。
3. プラグインのスキルや利用方法に変更があれば、ルートの `README.md` も更新します。マーケットプレイス定義にはバージョンを重複して記載しません。
4. GitHub Actions の `Check plugins` が成功し、SemVer の上げ幅が変更内容に合うことを確認してから `main` にマージします。
5. バージョン更新が `develop` にも反映されるよう、`main` を `develop` にマージします。

Git のタグと GitHub Release は使いません。プラグインごとにバージョンが違うため、リポジトリー単位のタグは意味を持たず、プラグインごとのタグは数が増えて見通しが悪くなるためです。バージョンは各 `plugin.json` で管理します。

バージョンは [Semantic Versioning](https://semver.org/) に従います（`v` は付けません）。

- パッチ: 後方互換のある修正、プラグイン内のドキュメント修正
- マイナー: 後方互換のあるスキル・MCP 設定・フックの追加や変更
- メジャー: 破壊的変更（スキルの改名・削除、既存ワークフローの互換性を壊す変更など）。`0.y.z` の間はマイナーで構いません

上げ幅は、変更内容のうち最大のものに合わせます。`plugins/` の外の変更（README、CONTRIBUTING など）ではバージョンを上げません。

## サードパーティーの資料

他者の文章・コード・テンプレート・仕様などを複製、要約、翻案して取り込むときは、出典のライセンスを確認し、同じ PR で、使うプラグインの `plugins/<plugin-name>/THIRD_PARTY_NOTICES.md` を更新します。リポジトリーのルートには置きません。ライセンスが許さない使い方は避け、リンクか自分の言葉での要約にとどめます。

## 関連ファイル

- [README.md](README.md): Codex マーケットプレイスの追加と利用
- [プラグインのドキュメント](docs/README.md): 各プラグインとスキルの概要
- [コミットメッセージのルール](plugins/murnana-git/skills/commit/references/commit-message.md): Why を中心にした gitmoji 形式
- [PR メッセージのルール](plugins/murnana-github/skills/pr-create/references/pr-message.md): PR のタイトルと本文
- `plugins/<plugin-name>/THIRD_PARTY_NOTICES.md`: プラグインごとの権利表記
