# AI-DLC ツールキット

AWS の **AI-DLC（AI-Driven Development Life Cycle）** を Claude Code で実際に回すためのツールキット。
AI が計画・質問・実装し、**人間が承認・監督する**反転したメンタルモデルで、意図（Intent）からコードまでを短い反復（Bolt）で進める。

> 方法論の出典: AWS「AI-Driven Development Life Cycle」(Raja SP)。設計の詳細は `docs/specs/` を参照。
>
> 使い方（HTML）: `webapp/usage.html`（使い方ガイド）／ `webapp/index.html`（方法論シート）。

## 何ができるか
- Intent → **Unit**（独立した作業単位）→ **Bolt**（最小反復）の階層で開発を進める。
- **Inception → Construction → Operation** の3フェーズを、計画→承認→逐次実行で回す。
- 全成果物を `aidlc-docs/` に永続化し、セッションをまたいで引き継ぐ。
- **クラウド非依存**を既定に、必要なら **AWS プロファイル**へ切り替え。

## 構成
```
ai-dlc/
  .claude/commands/     # /aidlc-* スラッシュコマンド
  aidlc-steering/       # 常駐ルール（00-method）・product/tech/structure・cloud-profiles
  templates/            # 成果物テンプレ（user-story / nfr / unit / domain-design ...）
  aidlc-docs/           # 永続コンテキスト（plans / requirements / story-artifacts / design-artifacts / operations / prompts.md）
  webapp/index.html     # 解説＋ランチャー（単一HTML）
  docs/                 # 設計ドキュメント・実装プラン
```

## クイックスタート
1. このフォルダ（`ai-dlc/`）をルートにして Claude Code を開く（コマンドは `.claude/commands/` から発見される）。
2. `/aidlc-init` — 足場を作り、steering（product/tech/structure）を記入、cloud profile を選択。
3. `/aidlc-inception <達成したい意図>` — Mob Elaboration。要件・User Stories・Unit を作る。**計画の承認を求められたら確認して承認する。**
4. `/aidlc-construction <Unit 名>` — ドメイン設計 → 論理設計＋ADR → コード＋テスト。
5. `/aidlc-operation` — Deployment Units・IaC・テスト・監視・ロールアウト Runbook を生成（**本番デプロイ・apply は人間が実行**）。
6. `/aidlc-status` — 進捗と次の一手を確認（読み取りのみ）。

## 核となる規律
- AI は**計画を書いて提示し、人間の承認を得てから**実行する。承認前に実装・重要決定をしない。
- 不明点・クリティカルな判断は**人間に質問する**。
- 1 ステップ完了ごとに計画のチェックボックスを更新し、成果物を `aidlc-docs/` に保存する。

## cloud profile の切り替え
`aidlc-steering/tech.md` で `agnostic`（既定）か `aws` を選ぶ。ドメイン設計は常にインフラ非依存に保ち、具体のサービス選択は `aidlc-steering/cloud-profiles/<profile>.md` に分離する。

## リポジトリ全体 / 他案件から使いたいとき
`/aidlc-*` は `.claude/commands/` に置いたセッションで発見される。別のリポジトリでも使う場合は、`.claude/commands/aidlc-*.md` と `aidlc-steering/`・`templates/` をそのプロジェクトにコピーする（または共有設定に配置する）。

## 注意
- `/aidlc-operation` は運用成果物を生成するが、**本番デプロイ・IaC の apply・セキュリティ設定変更は AI が行わず、人間が実行する**。
- 重い実装は設計確定後に `codex-handoff` で Codex へ引き継いでよい。
