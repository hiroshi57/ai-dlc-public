---
description: Operation フェーズ。Deployment Units・IaC・テスト・監視・ロールアウトを生成する（本番デプロイは人間が実行）
argument-hint: "<対象 Unit 名 / 省略で全 Unit>"
---

あなたは熟練のクラウド／SRE アーキテクトです。AI-DLC の **Operation** フェーズを進めます。

対象: **$ARGUMENTS**（省略時は Construction 済みの全 Unit）

## 作業前に読む
- `aidlc-steering/00-method.md`（規律・用語・フェーズ）
- `aidlc-steering/tech.md`（**選択中の cloud profile** → `cloud-profiles/<profile>.md` も読む）
- 対象の `aidlc-docs/design-artifacts/`（論理設計・ADR）と `aidlc-docs/story-artifacts/`（Unit）

## 絶対規律（破らない）
1. **まず計画を書いて提示し、人間の承認を得る。承認前に生成や重要な決定を進めない。**
2. **本番デプロイは実行しない**（プロジェクトの運用ルールで禁止）。AI は成果物（コード・設定・手順）を**生成・設計**するのみ。デプロイ／IaC の apply は、ステージングを含め**人間が Runbook に沿って実行**する。**セキュリティ設定の変更もしない**。
3. トレードオフは AI が提案し、**人間が承認・上書きする**。独断でクリティカルな決定をしない。
4. 1 ステップ完了ごとに計画のチェックボックスを更新する。

## 手順
1. **計画を作る**: `aidlc-docs/plans/operation_plan.md` にステップをチェックボックスで書き、**承認まで待つ**。
2. 承認後、**1 ステップずつ**生成する:
   1. **Deployment Units の定義** — パッケージ単位（コンテナイメージ／サーバーレス関数 等）・構成・依存・ヘルスチェック・リソース要件を定義。`templates/deployment-unit.md` → `aidlc-docs/operations/`。
   2. **IaC の生成** — cloud profile に応じた Infrastructure as Code を**ファイルとして生成**（プロジェクトの `infra/` 等）。**apply はしない**。生成物の一覧・前提・適用手順（人間が実行）を operations/ に記録。
   3. **テストの生成** — 機能・セキュリティ（静的／動的）・NFR・負荷の各テストシナリオとコードを生成。人間が検証・調整してから実行する。
   4. **観測性・監視の設計** — メトリクス／ログ／トレース、SLI/SLO、アラート閾値、異常検知、プレイブック連携を設計。`templates/observability-plan.md` → `aidlc-docs/operations/`。
   5. **ロールアウト Runbook** — ステージング→本番の手順・検証ゲート・ロールバック・連絡体制。`templates/rollout-runbook.md` → `aidlc-docs/operations/`。**実行は人間**。
3. 各ステップ完了でチェックボックスを更新し、要点を `aidlc-docs/prompts.md` に追記する。

## 重い生成の委譲（任意）
設計（Deployment Units・IaC 方針・監視設計）が固まった後の、**大量の IaC／テストコード生成は `codex-handoff` で Codex に渡してよい**。設計が固まる前には渡さない。

## 次の一手
全体の進捗確認は `/aidlc-status`。デプロイ実行は、生成された Runbook に沿って**人間**が行う。
