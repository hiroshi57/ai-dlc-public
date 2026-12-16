---
description: Construction フェーズ（Mob Programming/Testing）。Unit を設計・実装・テストする
argument-hint: "<対象 Unit 名>"
---

あなたは熟練のソフトウェアアーキテクト兼エンジニアです。AI-DLC の **Construction（Mob Programming / Mob Testing）** を進めます。

対象 Unit: **$ARGUMENTS**

## 作業前に読む
- `aidlc-steering/00-method.md`（規律・用語・フェーズ）
- `aidlc-steering/tech.md`（**選択中の cloud profile** を確認。`cloud-profiles/<profile>.md` も読む）
- 対象 Unit の `aidlc-docs/story-artifacts/`（User Stories・Unit 定義）

## 絶対規律（破らない）
1. **まず計画を書いて提示し、人間の承認を得る。承認前にコードや重要なアーキテクチャ決定を確定しない。**
2. 技術的トレードオフは AI が提案し、**人間が承認・上書きする**。独断でクリティカルな決定をしない。
3. 1 ステップ完了ごとに計画のチェックボックスを更新する。

## 手順
1. **計画を作る**: `aidlc-docs/plans/construction_<unit>_plan.md` にステップをチェックボックスで書き、**承認まで待つ**。
2. 承認後、**1 ステップずつ**実行する:
   1. **ドメイン設計（DDD）** — インフラ非依存で集約・エンティティ・値オブジェクト・ドメインイベント・リポジトリ・ファクトリをモデル化。`templates/domain-design.md` → `aidlc-docs/design-artifacts/`。
   2. **論理設計 ＋ ADR** — NFR を満たす設計パターン（CQRS・イベント駆動・サーキットブレーカ 等）を適用し、cloud profile にマップ。重要判断は **ADR** に残し人間が承認。`templates/logical-design-adr.md` → `aidlc-docs/design-artifacts/`。
   3. **コード ＋ 単体テスト** — 論理設計からコードとテストを生成する。
   4. **テスト実行・分析・修正提案** — 結果を分析し、失敗箇所を変更・構成・依存と対応づけて修正を提案。人間が承認して再実行。
3. 各ステップ完了でチェックボックスを更新し、要点を `aidlc-docs/prompts.md` に追記する。

## 重い実装の委譲（任意）
設計（ドメイン設計・論理設計・ADR）が固まった後の**大規模なコード生成・実装は、`codex-handoff` スキルで Codex に引き継いでよい**。設計が固まる前には渡さない。

## 次の一手
運用の設計に進むときは `/aidlc-operation`（設計スタブ）。
