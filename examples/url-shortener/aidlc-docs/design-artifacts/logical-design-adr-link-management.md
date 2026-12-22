# 論理設計 & ADR: リンク管理

## 論理設計の概要
`LinkService` が `LinkRepository`(port) を介してストアに読み書きする。ドメイン（ShortLink）はインフラに依存しない。URL 検証とコード採番はドメイン側。

## 適用する設計パターン
- **ポート/アダプタ（ヘキサゴナル）** — ストアを差し替え可能にし、NFR「保守性（ストア差し替え）」を満たす。
- **再試行によるコード一意性** — 採番時に存在確認し衝突なら再生成（NFR「拡張性」）。

## cloud profile へのマッピング
- **profile**: `agnostic`
- agnostic: ストアは `InMemoryLinkRepository`（デモ）。本番は KV アダプタに差し替え。
- aws に切替時: Lambda（解決/作成）＋ DynamoDB（LinkRepository の実体）にマップ（ADR-2 候補）。

---

## ADR-1: ストアをポートで隔離する
- **Status**: 承認
- **Context**: ストア技術を後で選びたい。NFR 保守性。
- **Decision**: `LinkRepository` を抽象 port にし、実体をアダプタで差し替える。
- **Alternatives**: サービスから直接 DB 呼び出し（却下: 技術に密結合）。
- **Consequences**: テストが容易（In-Memory）／アダプタ実装が別途必要。
- **承認**: 2026-12-22 ／ 運用者
