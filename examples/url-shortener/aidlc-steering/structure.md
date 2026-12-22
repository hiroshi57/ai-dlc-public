# 構造 steering（デモ）

## ディレクトリ構成
- `src/` 実装（ドメイン・サービス・リポジトリ）
- `tests/` 単体テスト
- `infra/` IaC（生成のみ・apply は人間）
- `aidlc-docs/` 永続コンテキスト

## 命名規約
Python は snake_case、クラスは PascalCase、テストは `test_*.py`。

## import / 依存の方針
`service → domain`、`service → repository(port)`。domain は外部に依存しない。

## 主要アーキテクチャ決定
ポート/アダプタでストアを隔離（ADR は `aidlc-docs/design-artifacts/`）。
