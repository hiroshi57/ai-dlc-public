# Operation 計画（Unit: リンク管理）

> 規律: 計画を提示 → **人間の承認** → 承認後に 1 ステップずつ生成。**本番デプロイ・apply は AI が行わず人間が実行**。

- [x] 1. Deployment Units の定義 → `operations/deployment-unit-link-api.md`
- [x] 2. IaC の生成（ファイル生成のみ・apply しない）→ `infra/`
- [x] 3. テストの生成（機能・セキュリティ・NFR・負荷のシナリオ）
- [x] 4. 観測性・監視の設計 → `operations/observability-plan.md`
- [x] 5. ロールアウト Runbook → `operations/rollout-runbook.md`

## 承認ログ
- 計画承認: 2026-12-22 ／ 承認者: 運用者（本一周テストの実行者として承認）

## 注記
- 本デモの IaC・Runbook は**生成物**。実際のデプロイ／apply は人間が Runbook に沿って実行する。
