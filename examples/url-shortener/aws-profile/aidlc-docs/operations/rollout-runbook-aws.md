# ロールアウト Runbook: link-api（cloud profile = aws）

> **実行は人間**。AI は手順生成のみで、本番デプロイ・`terraform apply` を実行しない。

- **対象**: link-api Lambda / <version>
- **cloud profile**: `aws`

## 前提条件（Pre-flight）
- [ ] テスト（機能・セキュリティ・NFR・負荷）が合格
- [ ] `terraform plan` の差分を人間がレビュー済み
- [ ] IAM は最小権限であることを確認

## ステージング手順（人間が実行）
1. `terraform workspace select staging && terraform apply`
2. スモーク: `POST /links` → `GET /{code}` が 302、`clicks` が増える

## 検証ゲート
- [ ] staging で API GW 5xx 率 < 1%・p95 < 50ms（CloudWatch）

## 本番手順（人間が実行・AI は実行しない）
1. `terraform workspace select prod && terraform apply`
2. Lambda エイリアスの加重ルーティングでカナリア（例: 10%）→ 監視 → 100%

## ロールバック
- 条件: 5xx 増加 / Errors 継続。手順: Lambda エイリアスを直前バージョンへ。

## 連絡体制
- 運用当番 → リード →（必要時）インフラ担当
