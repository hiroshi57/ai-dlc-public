# 論理設計 & ADR: <Unit 名 / 決定タイトル>

> 使い方: `/aidlc-construction` が `aidlc-docs/design-artifacts/` に生成。Domain Design を NFR 充足のため拡張し、設計パターンを適用。選択中の cloud profile に従う。**重要決定は人間が承認**。

## 論理設計の概要
- <ドメインモデルをどう配置・連携させるか。コンポーネント図の説明>

## 適用する設計パターン
- <例: CQRS / イベント駆動 / サーキットブレーカ / 冪等性> — 適用理由（どの NFR に効くか）

## cloud profile へのマッピング
- **profile**: `agnostic` | `aws`（`tech.md` の選択に従う）
- <profile に応じた技術選択。agnostic は抽象、aws は具体サービス>

---

## ADR-<番号>: <決定タイトル>
- **Status**: 提案 / 承認 / 却下 / 置換
- **Context**: <背景・制約・NFR>
- **Decision**: <採用した選択>
- **Alternatives**: <検討した代替と却下理由>
- **Consequences**: <良い帰結 / トレードオフ>
- **承認**: <日付 / 承認者（人間）>
