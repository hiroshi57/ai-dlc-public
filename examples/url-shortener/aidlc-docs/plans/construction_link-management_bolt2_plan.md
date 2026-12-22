# Construction 計画 — Bolt-2（Unit: リンク管理 / API 公開）

> 規律: 計画を提示 → **人間の承認** → 承認後に 1 ステップずつ実行し、完了ごとにチェック。

対象: Unit「リンク管理」の Bolt-2（API 公開・クリック参照）。

- [x] 1. API 設計（エンドポイントと契約）
  - `POST /links` {url} → 201 {code, short}
  - `GET /<code>` → 302（元 URL へ・クリック +1）
  - `GET /api/links/<code>/clicks` → 200 {clicks}
- [x] 2. 実装（標準ライブラリのみ・外部依存ゼロ）→ `src/api.py`
- [x] 3. API 単体テスト → `tests/test_api.py`
- [x] 4. テスト実行（API 4/4・全体 9/9 PASS）

## 承認ログ
- 計画承認: 2026-12-22 ／ 承認者: 運用者（本一周テストの実行者として承認）

## 注記
- ドメイン（Bolt-1）は不変。API は `LinkService` をポート越しに呼ぶのみ。
