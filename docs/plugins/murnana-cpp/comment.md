# コードコメント

C++のコードコメントを作成・レビュー・整理します。APIにはDoxygenを使い、実装には理由を説明するコメントを追加します。コミットメッセージや一般文書は対象外です。

会話で依頼内容を伝え、まだ明確でない場合は対象パス、範囲、希望も指定してください。Codexは[`SKILL.md`](../../../plugins/murnana-cpp/skills/comment/SKILL.md)から手順を読み込みます。

## 手順概要

- チェッカーは対象ファイルだけを独自のDoxygen設定で検証します。プロジェクトの`Doxyfile`はコマンド実行可能なフィルターを含められるため、検証時には読み込み・実行しません。
- 必ず守るルール
- 変更したコメント
- 提案(未適用)
- コミットメッセージ案（理由）
- 確認できなかった点(質問)
- 検証結果
- 注意点

## 関連資料

- [`references/doxygen.md`](../../../plugins/murnana-cpp/skills/comment/references/doxygen.md)
- [`references/project-rules.md`](../../../plugins/murnana-cpp/skills/comment/references/project-rules.md)
- [`references/what-goes-where.md`](../../../plugins/murnana-cpp/skills/comment/references/what-goes-where.md)
- [`scripts/check_comments.py`](../../../plugins/murnana-cpp/skills/comment/scripts/check_comments.py)
- [`scripts/cpp_comments.py`](../../../plugins/murnana-cpp/skills/comment/scripts/cpp_comments.py)

詳細な手順は元のスキルを正とし、このページでは利用者向けに概要を説明します。
