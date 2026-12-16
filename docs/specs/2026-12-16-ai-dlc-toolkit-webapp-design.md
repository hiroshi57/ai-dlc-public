# 設計ドキュメント: AI-DLC ツールキット（①）＋ 解説Webアプリ（②）

> 作成日: 2026-12-16 / 言語: ja
> 配置: 本リポジトリ直下 `ai-dlc/`（この worktree ブランチ `harness-work/ai-dlc-implementation-...` で実装し、ブランチ→PR で反映）
> 出典: AWS「AI-Driven Development Life Cycle」ホワイトペーパー（Raja SP）、同AWSブログ日本語訳、Kiro steering ドキュメント

---

## 1. 意図（Intent）と Why

AWS Raja SP の **AI-DLC 方法論**を、ユーザーの Claude Code ハーネス環境で **実際に回せる運用資産**として実装する。あわせて、方法論を説明し①への入口となる **単一HTML の解説Webアプリ**を作る。

**Why:** 既存 SDLC は人間主導の長期プロセスで、AI を後付けすると非効率が温存される。AI-DLC は「AI が計画・質問・実装、人間が承認・監督」という反転したメンタルモデルで、意図→コードを時間〜日単位（Bolt）で回す。これを一度きりの解説でなく、ユーザーの実案件で何度も使える**コマンド＋永続コンテキスト資産**にしておくことに価値がある。AWS 公式も導入経路を「Q Developer Rules ＋ Kiro カスタムワークフロー」と案内しており、steering（永続コンテキスト）＋ワークフロー（コマンド）の形が方法論の正統な実装である。

---

## 2. ゴール / 非ゴール / アンチゴール

### ゴール
- **①** 本リポジトリ直下 `ai-dlc/` に、AI-DLC を駆動する **スラッシュコマンド群**＋**steering 風の常駐ルール**＋**`aidlc-docs/` 永続コンテキスト構造**を実装。
- ① は **Inception ＋ Construction** を作り込む（Appendix A 準拠：計画→質問→**人間承認ゲート**→1ステップずつ実行・チェックボックス）。
- 対象クラウドは **クラウド非依存のコア ＋ 切替可能な AWS プロファイル**。
- **②** 外部依存ゼロの **単一HTML** で AI-DLC 解説＋①ランチャー。`dashboard-depth` と `zukan-builder` の品質基準に準拠。
- 全成果物・UI は **日本語**。

### 非ゴール（今回やらない）
- Operation フェーズのコマンド実体の作り込み（**設計・手順記述まで**に留め、実動は後続）。
- ② のウィザード(B)・ライブダッシュボード(C) 機能。
- サンプルアプリを AI-DLC で最後まで作る実動デモ（③）。
- 本番デプロイ（ユーザー CLAUDE.md §1 で禁止）。

### アンチゴール（これが起きたら失敗）
- ① のコマンドが **承認なしに実装を進める** → AI-DLC の核（人間承認ゲート）の破壊。
- aidlc-docs の成果物が **フェーズ間で引き継がれない**（毎回ゼロから）。
- ② が **AIっぽいテンプレ見た目**（紫グラデ・ガラス風カード・全部角丸と影・絵文字アイコン・均等グリッド）になる。
- AWS 前提が密結合し、**クラウド非依存で使えない**。

---

## 3. 制約

- Claude Code のスラッシュコマンド仕様（Markdown＋frontmatter）に沿う。コマンドは `ai-dlc/` をルートに開いたセッションで発見される前提。
- ユーザー CLAUDE.md: 大きな実装は Codex に引き継ぐ／ダッシュボード・可視化は `dashboard-depth`＋`zukan-builder` 両方に従う／単一HTML・外部依存ゼロ／日本語／トークン節約。
- `parallelism-policy`: 判断を共有する実装はファンアウトしない（①内部は solo で一貫実装）。
- Windows 環境・パス。
- ② は単一HTML、外部CDN依存ゼロ。

---

## 4. 検討した代替案（Approaches）

### ① ツールキットの実装形態
- **A: スラッシュコマンド中心（採用）** — `/aidlc-*` が各フェーズを駆動し、共有規律は steering 風 md に常駐。Claude Code に自然で、ユーザー既存の `/harness-*` と同系。フェーズの順序と承認ゲートを明示できる。
- B: スキル（SKILL.md）中心 — 発見が description 依存で、フェーズ順序・承認ゲートの制御が弱い。**却下**。
- C: 外部 CLI/フレームワーク（Node/Python 自前オーケストレータ） — 重く、Claude Code 外で保守コスト大。**却下**。

→ **A 採用**。共有規律は `aidlc-steering/` の md に置く。

### ② Web アプリの実装形態
- **A: 単一HTML 静的（採用）** — zukan-builder の「単一HTML・外部依存ゼロ」方針に合致。参照 Amplify サイトも静的解説。
- B: React/Vite SPA — ビルド・依存が必要。**却下**。

→ **A 採用**。

### ②のコンテンツの性格（ユーザー選択済み）
- **A: 説明＋ランチャー（採用）** / B: ウィザード（却下・後続候補） / C: ライブダッシュボード（却下・後続候補）。

---

## 5. 決めた How（設計の中身）

### 5.1 用語と規律（①②共通の正本）
- **階層**: `Intent`（高レベルの意図）→ `Unit`（独立デプロイ可能な凝集した作業単位＝DDD の境界づけ／Scrum の Epic 相当、User Story 群を含む）→ `Bolt`（Unit/タスク群の最小反復、数時間〜数日＝Scrum の Sprint 相当）。
- **フェーズ**: `Inception`（Mob Elaboration）→ `Construction`（Mob Programming / Mob Testing）→ `Operation`。
- **メンタルモデル（全フェーズ共通の反復）**: AI が計画を md に書く → 明確化質問 → **人間が承認** → 承認後に1ステップずつ実行し、チェックボックスを更新 → 成果物を `aidlc-docs/` に保存 → 次フェーズへ文脈を引き継ぐ。**重要決定は人間に委ねる**。
- **Scrum↔AI-DLC 用語対応**（②の対応表で使用）: Sprint→Bolt、Epic→Unit、Story Point/Velocity→（Business Value 等で再定義）。

### 5.2 ① ディレクトリ構成（リポジトリ直下 `ai-dlc/`）
```
ai-dlc/
  .claude/
    commands/
      aidlc-init.md            # 足場作成＋steering 雛形の対話記入＋cloud profile 選択
      aidlc-inception.md       # Mob Elaboration（Intent→Stories/NFR/Risks/Units/PRFAQ/推奨Bolts）
      aidlc-construction.md    # Mob Programming/Testing（Domain→Logical/ADR→Code→Tests）
      aidlc-operation.md       # 設計・手順記述のみ（スタブ。本番デプロイ禁止を明記）
      aidlc-status.md          # aidlc-docs を読み進捗（フェーズ/Unit/Bolt）を要約
  aidlc-steering/
    00-method.md               # AI-DLC 規律・用語・フェーズ定義（常駐の正本）
    product.md                 # 雛形: プロダクト意図・対象ユーザー・ビジネス目標
    tech.md                    # 雛形: スタック・制約（cloud-profile を参照）
    structure.md               # 雛形: ディレクトリ・命名・アーキ決定
    cloud-profiles/
      agnostic.md              # クラウド非依存の既定指針
      aws.md                   # 白書準拠の AWS プロファイル（Bedrock/Lambda/DynamoDB/CDK 等）
  aidlc-docs/                   # 成果物の置き場（初期は空＋README/.gitkeep）
    README.md
    plans/                      # 各ステップの計画md（チェックボックス）
    requirements/               # 要件・変更ドキュメント
    story-artifacts/            # User Stories
    design-artifacts/           # Domain/Logical 設計・ADR
    prompts.md                  # 実行プロンプトの履歴（追記）
  templates/                    # 成果物テンプレ（Inception/Construction が複製して使う）
    user-story.md  nfr.md  risk.md  prfaq.md  unit.md  bolt.md
    domain-design.md  logical-design-adr.md
  webapp/
    index.html                  # ② 単一HTML（説明＋ランチャー）
  docs/specs/2026-12-16-ai-dlc-toolkit-webapp-design.md  # 本書
  README.md                     # 使い方（日本語・クイックスタート）
```

### 5.3 各コマンドの振る舞い（すべて Appendix A のパターン）
各コマンド md は frontmatter（`description` / `argument-hint`）＋本文（Role 定義・「計画を md に書き承認を得る／重要決定を勝手にしない／1ステップずつ・チェックボックス更新」・保存先・次フェーズへの引き継ぎ）で構成。

- **`/aidlc-init`**: `aidlc-docs/` などの足場を作成（既存ならスキップ）。`aidlc-steering/` の product/tech/structure を対話的に記入。cloud profile（agnostic/aws）を選択し `tech.md` に記録。
- **`/aidlc-inception <intent>`**: Mob Elaboration。まず計画 md（チェックボックス）→承認待ち。承認後に逐次: ①明確化質問 → ②User Stories＋受入基準 → ③NFR → ④Risks → ⑤Units（疎結合・高凝集に分割）→ ⑥(任意)PRFAQ → ⑦測定基準 → ⑧推奨 Bolts。各成果物を所定フォルダへ保存。
- **`/aidlc-construction <unit>`**: Mob Programming/Testing。計画→承認後に逐次: ①Domain Design（DDD：集約/値オブジェクト/エンティティ/ドメインイベント/リポジトリ/ファクトリ）→ ②Logical Design＋ADR（NFR とパターン適用、cloud profile に従う）→ ③Code＋Unit Tests → ④テスト実行・結果分析・修正提案。**実装の重い部分は `codex-handoff` に渡す導線**を本文に明記。
- **`/aidlc-operation`**: スタブ。Deployment Units / IaC / 監視の手順を記述（実動コマンドは後続）。**本番デプロイ禁止**を明記。
- **`/aidlc-status`**: `aidlc-docs/` を読み、現在フェーズ・Unit/Bolt の進捗・未承認の計画を要約。

### 5.4 ② 単一HTML（`ai-dlc/webapp/index.html`）
- **セクション構成**:
  1. ヒーロー（AI-DLC とは・2大原則「AIが実行し人間が監視」「ダイナミックなチーム協働」）
  2. メンタルモデル図（計画→質問→承認→実行の反復ループ）
  3. 3フェーズ（Inception/Construction/Operation、各リチュアル：Mob Elaboration / Mob Programming・Testing / 監視）
  4. 成果物階層（Intent→Unit→Bolt）＋ Scrum↔AI-DLC 用語対応表
  5. Appendix A プロンプト集（**コピー可能**、①の対応コマンドにひも付け）
  6. 「①を使う」ランチャー（各 `/aidlc-*` コマンドのコピー、`aidlc-docs/` 構造の説明、クイックスタート）
- **品質**: `dashboard-depth`（多面・比較・図・将来/示唆まで）＋ `zukan-builder`（**様式プリセットを提示して選んでもらう**→1枚作って見せる→AIっぽさの指紋を排除→描画と数値の一致検証→単一HTML）。
- 日本語。外部依存ゼロ。ダーク/ライトは任意。

---

## 6. ビルダーに委ねる部分（Left to builder）
- 各コマンド md の具体文面（Appendix A の日本語テンプレ化）。
- ② の様式プリセット選定（zukan-builder 手順でユーザーに提示して決定）。
- `aws.md` / `agnostic.md` プロファイルの指針の粒度。
- 各テンプレ md の項目詳細。

---

## 7. 実行計画の方針（parallelism-policy 準拠）
- ① は用語・フェーズ定義という**共有判断**を持つ一群 → **solo で一貫実装**（ファンアウトしない）。中身はコマンド md とテンプレが中心で、重いコード生成は無い。
- ② は単一HTML。zukan-builder の様式選定後に実装。① と ② は独立ファイル集合だが用語・フェーズ定義を共有するため、同一コンテキストで **① → ②** の順。② の制作を `codex-handoff` に渡す選択肢も可。
- 各成果物の完成後に動作・見た目を確認（②は web-design-reviewer 相当の別目チェック）。

---

## 8. 受け入れ条件（Done の定義）
- ① `/aidlc-init`→`/aidlc-inception`→`/aidlc-construction` が、計画承認ゲートと aidlc-docs への保存を伴って一貫したフローとして成立し、README のクイックスタートで追える。
- ① がクラウド非依存で動き、aws プロファイル選択時のみ AWS 具体指針が効く。
- ② が単一HTMLで開け、外部依存ゼロ、AIっぽさの指紋が無く、①のコマンド/プロンプトをコピーできる。
- 全て日本語。本番デプロイ・セキュリティ設定変更を含まない。

---

## 9. ビルダー点検の反映（2026-12-16）

実装前に別エージェントで点検し、次の5点を解決・明文化した。

1. **Appendix A（白書本文）は取得済み。** 本セッションで参照 Amplify サイト＝白書本文を取得しており、Appendix A の各段プロンプト（Setup / User Stories / Units / Domain / Code / Architecture / IaC）を手元に保持している。①のコマンドと②のプロンプト集はこれに忠実化する。追加の外部取得は不要。
2. **② の様式はユーザー同席で選定。** 制作時に `zukan-builder` の手順で様式プリセットを提示し、ユーザーに選んでもらう（「いきなり作らない」を順守）。既定の自動選択はしない。
3. **`dashboard-depth` は「概念の深さ」として適用。** ②は実データを持たない解説のため、多面分解・Scrum↔AI-DLC 比較表・フェーズ別の掘り下げ・成熟度/展望の記述で深さを出す。**数値・チャートの捏造はしない**（時系列/予測の作図もしない）。アンチゴール遵守。
4. **①の利用 UX は「`ai-dlc/` をルートに開いたセッションで `/aidlc-*` を使う」。** README クイックスタートもこれに準拠。リポジトリ全体や他案件から使いたい場合の任意手順（コマンドの配置/コピー）は README に補足する。
5. **①の Done は静的な構造検証。** ファイル/frontmatter/テンプレ/フォルダの存在と、README の手順を読んで追えることで判定。人間承認ゲートを持つ対話コマンドの非対話的ドライランはしない。
