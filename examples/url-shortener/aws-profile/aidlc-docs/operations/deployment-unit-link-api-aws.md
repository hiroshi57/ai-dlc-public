# Deployment Unit: link-api（cloud profile = aws）

- **対象 Unit**: リンク管理（link-management）
- **パッケージ種別**: Lambda 関数（zip またはコンテナイメージ）
- **成果物**: `link-api` Lambda ＋ `shortlinks` DynamoDB テーブル ＋ API Gateway HTTP API

## 構成
- **関数**: `link-api`（ランタイム python3.13、ハンドラは `LinkService` を呼ぶ薄い層）
- **テーブル**: `shortlinks`（PK=`code`、On-Demand）
- **API**: API Gateway HTTP API（`POST /links` / `GET /{code}` / `GET /api/links/{code}/clicks`）
- **IAM（最小権限）**: `dynamodb:GetItem` `PutItem` `UpdateItem` を `shortlinks` のみに許可
- **環境変数**: `TABLE_NAME=shortlinks`（秘密は含めない）

## リソース要件
- Lambda メモリ 256MB・タイムアウト 5s・予約同時実行は負荷に応じ設定

## ロールバック単位
- Lambda エイリアスを直前バージョンへ戻す（データは DynamoDB 側に残る）

## 適用（人間が実行）
- `infra/main.tf` を人間がレビューし `terraform apply`。AI は生成のみ・実行しない。
