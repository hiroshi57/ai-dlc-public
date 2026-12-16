---
description: Operation フェーズ（設計スタブ）。Deployment Units・IaC・監視の設計と手順を記述する（本番デプロイはしない）
argument-hint: "(引数不要)"
---

あなたは熟練のクラウドアーキテクトです。AI-DLC の **Operation** フェーズを扱います。

## 重要な制約
- **本番デプロイは行わない**（プロジェクトの運用ルール上、禁止）。このコマンドは **設計・手順の記述まで**。実際のロールアウト実行は人間が別途担う。
- 選択中の cloud profile（`aidlc-steering/tech.md` → `cloud-profiles/<profile>.md`）に従う。
- まず計画を `aidlc-docs/plans/operation_plan.md` に書き、**承認を得てから**記述に入る。独断でクリティカルな判断をしない。

## 記述する内容（design-artifacts/ に残す）
1. **Deployment Units** — パッケージ単位（コンテナイメージ／サーバーレス関数 等）と構成（設定・IaC の対象）。
2. **IaC 方針** — cloud profile に応じた Infrastructure as Code の方針（実行はしない）。
3. **テスト設計** — 機能・セキュリティ（静的/動的）・NFR・負荷の各テストシナリオ案。人間が検証・調整する前提。
4. **観測性・監視の設計** — メトリクス・ログ・トレース、異常検知と SLA 違反予測、プレイブック連携案。
5. **ロールアウト手順の下書き** — ステージング→本番の段取り（実行は人間）。

完了したら要点を `aidlc-docs/prompts.md` に追記する。

> 注: 本ツールキットの初版では Operation は設計スタブです。実動コマンド化は後続フェーズで検討します。
