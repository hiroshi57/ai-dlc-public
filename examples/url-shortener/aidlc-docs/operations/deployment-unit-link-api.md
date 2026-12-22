# Deployment Unit: link-api

- **対象 Unit**: リンク管理（link-management）
- **パッケージ種別**: コンテナイメージ（agnostic。aws 切替時はコンテナ or 関数）
- **成果物（アーティファクト）**: `link-api:<version>` イメージ

## 構成
- **設定／環境変数**: `STORE_URL`（値は秘密管理へ。ここに秘密を書かない）
- **依存**: KV ストア（LinkRepository の実体）
- **ヘルスチェック**: `GET /healthz`（API 公開 Bolt で追加）

## リソース要件
- CPU 0.25 / メモリ 128Mi / 最小1・最大4（解決トラフィックに応じスケール）

## ロールバック単位
- 直前のイメージタグへ切り戻し（状態は KV 側に残る）

## 適用（人間が実行）
- `infra/` の IaC を人間がレビューし apply。AI は生成のみ・実行しない。
