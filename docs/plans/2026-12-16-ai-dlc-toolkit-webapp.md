# AI-DLC ツールキット（①）＋解説Webアプリ（②）実装プラン

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** AWS AI-DLC 方法論を Claude Code のスラッシュコマンド＋永続コンテキストとして実装し（①）、方法論を解説し①への入口となる単一HTML（②）を作る。

**Architecture:** ① は `ai-dlc/` 配下に steering 風の常駐ルール・成果物テンプレ・`aidlc-docs/` 永続構造・`/aidlc-*` コマンド群を置く。各コマンドは白書 Appendix A の規律（計画→質問→人間承認→逐次実行・チェックボックス）に従う。② は外部依存ゼロの単一HTML 解説＋ランチャー。両者は用語・フェーズ定義を共有するため同一コンテキストで ①→② の順に逐次実装（parallelism-policy: 判断はファンアウトしない）。

**Tech Stack:** Markdown（コマンド/steering/テンプレ/docs）、HTML+CSS+バニラJS（②、CDN依存ゼロ）。実行環境は Claude Code / Windows。

**Spec:** `ai-dlc/docs/specs/2026-12-16-ai-dlc-toolkit-webapp-design.md`

## Global Constraints

- 全成果物・UI は**日本語**。
- 核の規律＝**計画→質問→人間承認ゲート→1ステップずつ実行・チェックボックス／重要決定は人間に委ねる**（破ったらアンチゴール）。
- 対象クラウドは**クラウド非依存のコア＋切替可能な AWS プロファイル**。AWS 固有語はコア（00-method/コマンド本文/agnostic.md）に漏らさず、`cloud-profiles/aws.md` にのみ置く。
- ② は**単一HTML・外部CDN/ネットワーク依存ゼロ**。`dashboard-depth` は「概念の深さ」で適用し、**数値・チャートを捏造しない**。
- 本番デプロイ・セキュリティ設定変更を含まない。`/aidlc-operation` は設計スタブで本番デプロイ禁止を明記。
- 成果物内容は白書 Appendix A に忠実（Appendix A は取得済み・spec §9-1）。
- コミットメッセージ規約（`feat:`/`docs:` 等）に従い、末尾に `Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>`。

## Review Focus

1. **承認ゲート抜け** — `/aidlc-inception` `/aidlc-construction` の本文に「計画を提示し承認を待つ／承認前に実装や重要決定をしない」が明記されているか（Task 4 で grep 検証）。
2. **フェーズ間のコンテキスト断絶** — 各コマンドが前段成果物（`aidlc-docs/*`）の参照と保存先を明記しているか（Task 4 で検証）。
3. **②への外部依存混入** — `index.html` に `http://`/`https://` の `src`/`href`/`link`/`script`/フォント/CDN 参照が無いか（Task 6 で grep＝0件）。
4. **②の数値捏造** — ②に白書に無い定量値・架空チャートが無いか（Task 6 の別目レビューで確認）。
5. **AWS 前提のコア漏れ** — `aidlc-steering/00-method.md` とコマンド本文に AWS 固有サービス名が無く、`aws.md` にのみ存在するか（Task 1・Task 4 で grep 検証）。

---

### Task 1: steering 基盤（規律・用語・フェーズ・クラウドプロファイル）

**Files:**
- Create: `ai-dlc/aidlc-steering/00-method.md`（規律の正本）
- Create: `ai-dlc/aidlc-steering/product.md` `tech.md` `structure.md`（雛形）
- Create: `ai-dlc/aidlc-steering/cloud-profiles/agnostic.md` `aws.md`

**Interfaces:**
- Produces: 用語（Intent/Unit/Bolt）、フェーズ定義（Inception/Construction/Operation）、承認ゲート規律、cloud profile の切替方法。以降の全コマンドがこれを参照する。

- [ ] **Step 1: 00-method.md を作成** — spec §5.1 の用語・フェーズ・メンタルモデル（計画→質問→承認→逐次・チェックボックス／重要決定は人間）を記述。AWS 固有語は入れない。
- [ ] **Step 2: product/tech/structure.md 雛形を作成** — 各見出しのみの記入待ちテンプレ。`tech.md` は選択した cloud profile を記録する欄を持つ。
- [ ] **Step 3: cloud-profiles/agnostic.md・aws.md を作成** — agnostic＝クラウド非依存の既定指針（DDD/論理設計は汎用）。aws＝白書準拠（Bedrock/Lambda/DynamoDB/CDK 等）。
- [ ] **Step 4: 検証** — 全6ファイルが存在し、`00-method.md` に `Intent`/`Unit`/`Bolt` と `承認` を含む。コア漏れ検査: `aidlc-steering/00-method.md product.md tech.md structure.md cloud-profiles/agnostic.md` に `Bedrock|Lambda|DynamoDB|CloudFormation|CDK` が 0 件（aws.md のみヒット）。
  Run: `grep -lE 'Bedrock|Lambda|DynamoDB|CloudFormation|CDK' ai-dlc/aidlc-steering/00-method.md ai-dlc/aidlc-steering/product.md ai-dlc/aidlc-steering/tech.md ai-dlc/aidlc-steering/structure.md ai-dlc/aidlc-steering/cloud-profiles/agnostic.md`
  Expected: 出力なし（ヒット0）。
- [ ] **Step 5: Commit** — `feat: AI-DLC steering 基盤（規律・用語・フェーズ・cloud profiles）を追加`

---

### Task 2: 成果物テンプレート

**Files:**
- Create: `ai-dlc/templates/user-story.md` `nfr.md` `risk.md` `prfaq.md` `unit.md` `bolt.md` `domain-design.md` `logical-design-adr.md`

**Interfaces:**
- Produces: Inception/Construction のコマンドが複製して使う成果物フォーマット（見出し・必須項目）。

- [ ] **Step 1: 8テンプレを作成** — それぞれ spec §5.3 で各フェーズが生成する成果物に対応（user-story＝Role/As a-I want-So that＋受入基準、nfr、risk、prfaq、unit＝含む stories・疎結合理由、bolt＝スコープ/期間、domain-design＝DDD 要素、logical-design-adr＝ADR 形式）。各テンプレ冒頭に「使い方」1行。
- [ ] **Step 2: 検証** — 8ファイルが存在し、各ファイルが最低1つの `#` 見出しを持つ。
  Run: `for f in ai-dlc/templates/*.md; do head -1 "$f"; done`
  Expected: 8行、各行が内容を持つ。
- [ ] **Step 3: Commit** — `feat: AI-DLC 成果物テンプレート8種を追加`

---

### Task 3: aidlc-docs 永続コンテキスト足場

**Files:**
- Create: `ai-dlc/aidlc-docs/README.md`（構造の説明）
- Create: `ai-dlc/aidlc-docs/prompts.md`（実行プロンプト履歴・追記用、初期は見出しのみ）
- Create: `ai-dlc/aidlc-docs/plans/.gitkeep` `requirements/.gitkeep` `story-artifacts/.gitkeep` `design-artifacts/.gitkeep`

**Interfaces:**
- Produces: コマンドが成果物を保存する先のフォルダ構造。

- [ ] **Step 1: README.md と prompts.md を作成** — README に各サブフォルダの用途（spec §5.2）を記述。
- [ ] **Step 2: 4サブフォルダに .gitkeep を作成**。
- [ ] **Step 3: 検証** — 全フォルダ・ファイルが存在。
  Run: `ls ai-dlc/aidlc-docs/ ai-dlc/aidlc-docs/plans ai-dlc/aidlc-docs/requirements ai-dlc/aidlc-docs/story-artifacts ai-dlc/aidlc-docs/design-artifacts`
  Expected: README.md・prompts.md と4フォルダ（各 .gitkeep）が見える。
- [ ] **Step 4: Commit** — `feat: aidlc-docs 永続コンテキスト足場を追加`

---

### Task 4: スラッシュコマンド群

**Files:**
- Create: `ai-dlc/.claude/commands/aidlc-init.md` `aidlc-inception.md` `aidlc-construction.md` `aidlc-operation.md` `aidlc-status.md`

**Interfaces:**
- Consumes: Task 1 の steering（規律・用語・cloud profile）、Task 2 のテンプレ、Task 3 の保存先。
- Produces: 利用者が叩く5コマンド。各 md は frontmatter `description`・`argument-hint`（必要なもの）＋本文（Role／承認ゲート規律／参照する steering・テンプレ／保存先／次フェーズ引き継ぎ）。

- [ ] **Step 1: 5コマンドを作成** — spec §5.3 の振る舞いに従う。`inception`・`construction` 本文に「計画を md に書いて提示 → 承認を待つ → 承認前に実装・重要決定をしない → 1ステップずつ・チェックボックス更新」を明記。`construction` に codex-handoff 導線、`operation` に本番デプロイ禁止＋スタブ明記。各コマンドは前段成果物（`aidlc-docs/*`）を参照し、生成物の保存先を明記。
- [ ] **Step 2: frontmatter 検証** — 各ファイル先頭に `---` で囲む frontmatter と `description:` がある。
  Run: `for f in ai-dlc/.claude/commands/*.md; do echo "== $f"; sed -n '1,6p' "$f"; done`
  Expected: 各ファイル先頭が `---`＋`description:` を含む。
- [ ] **Step 3: 承認ゲート検証（Review Focus 1）** — inception・construction に承認待ち文言。
  Run: `grep -lE '承認' ai-dlc/.claude/commands/aidlc-inception.md ai-dlc/.claude/commands/aidlc-construction.md`
  Expected: 2ファイルともヒット。
- [ ] **Step 4: 本番デプロイ禁止・コア漏れ検証（Review Focus 5）** — `aidlc-operation.md` に本番デプロイ禁止。コマンド本文に AWS 固有語が無い。
  Run: `grep -l '本番' ai-dlc/.claude/commands/aidlc-operation.md; grep -lE 'Bedrock|DynamoDB' ai-dlc/.claude/commands/*.md`
  Expected: operation はヒット、AWS 固有語の grep は出力なし。
- [ ] **Step 5: Commit** — `feat: /aidlc-* スラッシュコマンド5種を追加`

---

### Task 5: ツールキット README（クイックスタート）＝ ① 完成

**Files:**
- Create: `ai-dlc/README.md`

**Interfaces:**
- Consumes: Task 1〜4 の全体像。

- [ ] **Step 1: README を作成** — AI-DLC の1段落説明、クイックスタート（`ai-dlc/` をルートに Claude Code を開く → `/aidlc-init` → `/aidlc-inception <intent>` → `/aidlc-construction <unit>`）、cloud profile 切替、`aidlc-docs/` の見方、リポジトリ全体/他案件から使う場合の任意手順、`/aidlc-operation` は設計スタブである旨。
- [ ] **Step 2: 検証（Done ① 構造）** — spec §8 の構造が揃う。
  Run: `ls ai-dlc/.claude/commands ai-dlc/aidlc-steering ai-dlc/templates ai-dlc/aidlc-docs && test -f ai-dlc/README.md && echo OK`
  Expected: 5コマンド・steering 一式・テンプレ・aidlc-docs・README が揃い `OK`。
- [ ] **Step 3: Commit** — `docs: AI-DLC ツールキット README（クイックスタート）を追加`

---

### Task 6: ② 単一HTML 解説＋ランチャー

**Files:**
- Create: `ai-dlc/webapp/index.html`

**Interfaces:**
- Consumes: Task 1 の用語・フェーズ定義、Task 4 のコマンド名、白書 Appendix A のプロンプト。

- [ ] **Step 1: zukan-builder を起動し様式プリセットをユーザーに提示** — spec §5.4／§9-2。ユーザーが様式を選ぶまで本実装に入らない。
- [ ] **Step 2: 選定様式で1セクション（ヒーロー＋メンタルモデル図）を作ってユーザーに見せる** — AIっぽさの指紋を避ける。
- [ ] **Step 3: 全セクションを実装** — spec §5.4 の6セクション（ヒーロー/2大原則・メンタルモデル図・3フェーズ＋リチュアル・成果物階層＋Scrum↔AI-DLC 対応表・Appendix A プロンプト集(コピー可)・①ランチャー(コマンドコピー)）。数値・チャートの捏造なし（概念の深さ＝比較表・分解・展望）。コピーはバニラJS。
- [ ] **Step 4: 外部依存ゼロ検証（Review Focus 3）** — CDN/ネットワーク参照が無い。
  Run: `grep -nE 'https?://|cdn|googleapis|unpkg|jsdelivr' ai-dlc/webapp/index.html`
  Expected: 出力なし（本文テキスト内のURL言及を除き、`src`/`href`/`link`/`@import` に該当なし。ヒットした場合は読み込み参照でないことを目視確認）。
- [ ] **Step 5: 別目レビュー（Review Focus 4）** — web-design-reviewer 相当で、AIっぽさの指紋・数値捏造・描画と内容の一致を確認し、指摘を反映。
- [ ] **Step 6: 描画確認** — ブラウザペインで開き、6セクションが表示されプロンプト/コマンドのコピーが動く。
- [ ] **Step 7: Commit** — `feat: AI-DLC 解説＋ランチャー（単一HTML）を追加`

---

## Self-Review

- **Spec coverage:** §5.1→Task1、§5.2 構造→Task1-5、§5.3 コマンド→Task4、§5.4 ②→Task6、§8 Done→Task5 Step2・Task6。テンプレ（§5.2）→Task2、永続構造→Task3。欠落なし。
- **Step scan:** 各ステップは1つの作成または1つの検証に対応。内容の逐語化は避け spec を参照。
- **Type consistency:** コマンド名 `/aidlc-init|inception|construction|operation|status` は全タスクで一致。フォルダ名 `aidlc-steering`/`aidlc-docs`/`templates`/`webapp` 一致。
- **Review Focus:** 5項目すべてに検証ステップを所有タスクへ配置（1,2,5→Task4、3,4→Task6、5→Task1 も）。
- **Proportion:** プランは spec と同程度で、内容は spec を参照。転記になっていない。
