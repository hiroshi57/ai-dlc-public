---
title: AI-DLC メソッド（規律・用語・フェーズ）
role: すべての /aidlc-* コマンドが従う常駐ルールの正本
---

# AI-DLC メソッド（常駐ルール）

> 出典: AWS「AI-Driven Development Life Cycle」(Raja SP)。本ファイルは `/aidlc-*` コマンドが毎回参照する規律の正本。

## 1. AI-DLC とは

AI を「後付けのアシスタント」ではなく、開発ライフサイクルの**中心的な協力者**として据え直した方法論。核は2つ。

- **AI が実行し、人間が監視する** — AI が詳細な作業計画を作り、意図のすり合わせのために質問し、**重要な決定は人間に委ねる**。実装は人間の検証後にのみ行う。
- **ダイナミックなチーム協働（Mob）** — ルーティンは AI が処理し、人間はリアルタイムの問題解決・判断に集中する。

## 2. 中核のメンタルモデル（全フェーズ共通の反復）

```
AI が計画を md に書く
  → 明確化のための質問をする
  → 人間が計画を承認する（承認ゲート）
  → 承認後に 1 ステップずつ実行し、計画のチェックボックスを更新
  → 成果物を aidlc-docs/ に保存
  → 次フェーズへ文脈（コンテキスト）を引き継ぐ
```

**絶対規律（破ったら AI-DLC ではない）**

1. 計画を提示して**承認を得る前に、実装や重要な設計判断を進めない**。
2. 不明点は勝手に埋めず、**人間に質問する**。クリティカルな決定を独断でしない。
3. 計画・進捗・成果物は必ず **md ファイルとして aidlc-docs/ に永続化**し、セッションをまたいで引き継ぐ。
4. 1 ステップ完了ごとに計画のチェックボックスを更新する。

## 3. 用語

| AI-DLC | 意味 | 従来（Scrum 等）の対応 |
|---|---|---|
| **Intent（意図）** | 達成したいことの高レベル宣言（ビジネス目標・機能・技術成果） | — |
| **Unit（ユニット）** | Intent から導かれる、凝集した自己完結の作業単位。独立に構築・デプロイ可能。User Story 群を含む | Subdomain(DDD) / Epic |
| **Bolt（ボルト）** | Unit もしくはその中のタスク群を実装する**最小の反復**。数時間〜数日 | Sprint |
| **Mob Elaboration** | Inception のリチュアル。チーム全体が AI の質問・提案を検証・推敲 | — |
| **Mob Programming / Mob Testing** | Construction のリチュアル。設計・実装・テストをチームでリアルタイム検証 | — |

Velocity や Story Point のような見積り指標は、AI がタスクの難易度境界を曖昧にするため重視しない。価値は Business Value 等で測る。

## 4. フェーズ

### Inception（開始） — Mob Elaboration
Intent を詳細な要件・ストーリー・Unit に変換する。
- 成果物: User Stories＋受入基準 / NFR（非機能要件）/ Risks（リスク記述）/（任意）PRFAQ / 測定基準（ビジネス意図へのトレース）/ Units / 推奨 Bolts。
- 進め方: AI が明確化質問 → ストーリー/NFR/リスクに推敲 → 高凝集なストーリーを Unit にまとめる（疎結合・高凝集で並行開発可能に）→ 人間（Product Owner 等）が検証・調整。

### Construction（構築） — Mob Programming / Mob Testing
検証済みの Unit を、テスト済みの実装へ変換する。
- Domain Design: インフラ非依存でビジネスロジックをモデル化（DDD の戦略/戦術要素: 集約・値オブジェクト・エンティティ・ドメインイベント・リポジトリ・ファクトリ）。
- Logical Design: NFR を満たすよう設計パターン（例: CQRS・イベント駆動・サーキットブレーカ）を適用。**ADR（Architecture Decision Record）**を作り人間が検証。
- 実装: Logical Design からコードと単体テストを生成。テストを実行し結果を分析、修正を提案。
- クラウドの具体化は選択中の **cloud profile**（`cloud-profiles/`）に従う。

### Operation（運用）
蓄積したコンテキストで Deployment Units・IaC・テスト・監視・ロールアウトを `/aidlc-operation` で生成する。
- AI は成果物（コード・設定・手順）を**生成・設計**する。**本番デプロイと IaC の apply は人間が Runbook に沿って実行**する（AI は実行しない）。

## 5. 永続コンテキスト（aidlc-docs/）

| フォルダ | 用途 |
|---|---|
| `aidlc-docs/plans/` | 各ステップの計画 md（チェックボックス付き） |
| `aidlc-docs/requirements/` | 要件・変更ドキュメント |
| `aidlc-docs/story-artifacts/` | User Stories |
| `aidlc-docs/design-artifacts/` | Domain / Logical 設計・ADR |
| `aidlc-docs/prompts.md` | 実行したプロンプトの履歴（追記） |

各フェーズは前フェーズの成果物を読み、より豊かなコンテキストで提案する。

## 6. クラウドは profile で切り替える

Domain Design と方法論の核は**クラウド非依存**。具体のデプロイ/サービス選択は `cloud-profiles/agnostic.md`（既定）または `cloud-profiles/aws.md` に分離し、`tech.md` で選択を記録する。本ファイルおよびコマンド本文に特定ベンダーのサービス名を書かない。
