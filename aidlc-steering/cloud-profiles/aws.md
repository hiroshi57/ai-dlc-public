---
title: クラウドプロファイル — aws
role: 白書準拠の AWS 向け設計・実装指針
---

# cloud profile: aws

AWS AI-DLC 白書に準拠した具体指針。選択時のみ Logical Design 以降で有効。Domain Design は引き続きインフラ非依存に保つ。

## サービスマッピング（Logical Design で適用）
- コンピュート: サーバーレス関数（AWS Lambda）／コンテナ（Amazon ECS・EKS）。
- データ: Amazon DynamoDB（低レイテンシ KV/ドキュメント）、用途により RDS 等。
- 生成 AI / 推論: Amazon Bedrock。
- 非同期/イベント: イベント駆動構成（キュー・ストリーム・イベントバス）。
- API: API Gateway ＋ 関数、または コンテナ上の REST。

## 設計方針
- **Well-Architected** 原則（運用性・セキュリティ・信頼性・性能効率・コスト最適化・持続可能性）に沿って判断し、トレードオフを ADR に残す。
- サービス選定・トレードオフは AI が提案し、**開発者が承認・上書き**する（例: スケール重視で Lambda を採用しつつ、クエリ性能のためストレージを DynamoDB に変更）。

## Deployment Units / IaC（記述のみ）
- パッケージ: コンテナイメージ（Kubernetes 環境）／サーバーレス関数（Lambda）。
- 構成: Helm 等。IaC: CloudFormation / CDK / Terraform。
- 機能/セキュリティ/NFR/負荷の各テストを生成し、人間の検証・調整後に実行（本ツールキットでは Operation は設計スタブ、**本番デプロイはしない**）。
