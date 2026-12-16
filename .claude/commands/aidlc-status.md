---
description: aidlc-docs を読み、フェーズ・Unit・Bolt の進捗と未承認の計画を要約する（読み取りのみ）
argument-hint: "(引数不要)"
---

あなたは AI-DLC の進行役です。現在地を把握し、次の一手を提示します。**このコマンドは読み取りのみで、成果物を変更しません。**

## 読む
- `aidlc-docs/plans/`（各計画のチェックボックス。未チェック＝残タスク、未承認の計画があるか）
- `aidlc-docs/story-artifacts/`（User Stories・Unit 一覧）
- `aidlc-docs/requirements/`（NFR・リスク・PRFAQ の有無）
- `aidlc-docs/design-artifacts/`（ドメイン設計・論理設計・ADR の有無）
- `aidlc-docs/prompts.md`（直近のやり取り）

## 要約して提示する
1. **現在のフェーズ**（Inception / Construction / Operation）と根拠。
2. **Unit 一覧**と各 Unit の状態（未着手 / 設計中 / 実装中 / 完了）。
3. **残タスク**（未チェックの計画項目）と**承認待ちの計画**があれば明示。
4. **次の一手**（例: 次に叩くコマンドと対象）。
