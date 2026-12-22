# aidlc-docs — 永続コンテキスト

AI-DLC の全成果物をここに保存し、フェーズ・セッションをまたいで引き継ぐ。`/aidlc-*` コマンドが読み書きする。

| フォルダ / ファイル | 用途 | 主に書くコマンド |
|---|---|---|
| `plans/` | 各ステップの計画 md（チェックボックス付き）。**承認前の計画**もここ | すべて |
| `requirements/` | 要件・NFR・リスク・変更ドキュメント | `/aidlc-inception` |
| `story-artifacts/` | User Stories・Unit 定義 | `/aidlc-inception` |
| `design-artifacts/` | ドメイン設計・論理設計・ADR | `/aidlc-construction` |
| `operations/` | Deployment Units・IaC 記録・監視設計・ロールアウト Runbook | `/aidlc-operation` |
| `prompts.md` | 実行したプロンプトの履歴（追記） | すべて |

## 規律
- AI は**計画を `plans/` に書いて人間の承認を得てから**実行する。
- 1 ステップ完了ごとに計画のチェックボックスを更新する。
- 成果物テンプレは `../templates/` を複製して使う。
