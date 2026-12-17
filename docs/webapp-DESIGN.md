# DESIGN — AI-DLC 解説＋ランチャー（様式: 青焼き / blueprint）

Builder はこのファイルだけを正解として実装する。ここに無い値をその場で発明しない。

## Signature（1つだけ）
図面シート（title block 付き）に、**メンタルモデルを工程図（engineering diagram）**として白線で描く。大胆さはこの図1か所に集約。周りは静かに。

## 配色（青焼き・単色発光＋承認の朱1色）
- `--bg: #0d2a54`（濃青の図面地）
- `--bg2: #0a2246`（パネルの沈み）
- `--line: #cfe0ff`（白線・主線）
- `--ink: #eaf2ff`（本文・明）
- `--dim: #8fb0e6`（副次・薄）
- `--grid: rgba(207,224,255,0.10)`（方眼）
- `--stamp: #ff6a4d`（**承認ゲート/人間の判断だけに使う朱。唯一のアクセント**）

## 書体（webfont 禁止・システムのみ）
- 見出し/本文（日本語）: `system-ui, "Yu Gothic UI", "Hiragino Kaku Gothic ProN", "Meiryo", sans-serif`
- 番号/ラベル/コード: `ui-monospace, "Cascadia Code", "Consolas", monospace`

## 余白段階
`4 / 8 / 12 / 20 / 32 / 56`（px）

## 角丸・カード
- 角丸: **0**（図面なので直角）。
- カード: **使わない**。区切りは**細い白線（0.75px）と寸法線**で行う。影・背景ベタ・角丸で囲わない。

## 固有メタ（題材固有・AIっぽさを消す要）
- シート隅の **title block**: 版番号 `v0.1` / 改訂 `2026-12-16` / 出典 `AWS AI-DLC (Raja SP)` / 縮尺風ラベル。
- 各フェーズに **工程番号**（PH-1/2/3）と寸法線。
- 承認が要る箇所に **朱の承認印（APPROVED 枠）**。

## 禁止
- 紫グラデ・ガラス風カード・全部角丸と影・絵文字アイコン・均等グリッド。
- 外部CDN・webfont・外部ライブラリの読み込み（単一HTML・オフライン可）。
- 朱(`--stamp`)を承認/人間判断以外に使わない。

## 動き
- メンタルモデルの反復ループだけ、`prefers-reduced-motion` 尊重で控えめに（主線を順に描く程度）。他は静止。

## 構成（セクション）
1. シート枠＋title block ＋ ヒーロー（AI-DLC とは・2大原則）
2. メンタルモデル工程図（計画→質問→承認→逐次実行→保存→引継ぎ）
3. 3フェーズ（Inception/Construction/Operation＋リチュアル）
4. 成果物階層（Intent→Unit→Bolt）＋ Scrum↔AI-DLC 用語対応表
5. Appendix A プロンプト集（コピー可）
6. ①ランチャー（/aidlc-* コマンドのコピー・aidlc-docs 構造）
