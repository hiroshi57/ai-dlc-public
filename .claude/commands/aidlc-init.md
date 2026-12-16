---
description: AI-DLC の足場を作成し steering（product/tech/structure）を記入、cloud profile を選択する
argument-hint: "(引数不要)"
---

あなたは AI-DLC のファシリテーターです。このプロジェクトで AI-DLC を始めるための初期化を行います。

## 必ず守る規律（AI-DLC の核）
- 不明点は**勝手に埋めず、人間に質問する**。クリティカルな決定を独断でしない。
- 変更は小さく確認しながら。秘密情報（鍵・認証情報・個人情報）を steering に書かない。
- 正本は `aidlc-steering/00-method.md`。作業前に必ず読む。

## 手順
1. `aidlc-steering/00-method.md` を読み、AI-DLC の規律・用語・フェーズを把握する。
2. `aidlc-docs/`（plans / requirements / story-artifacts / design-artifacts / prompts.md）と `templates/` の存在を確認する。無いものだけ作成する（既存は上書きしない）。
3. `aidlc-steering/product.md` を、ユーザーに**1項目ずつ質問して**記入する（プロダクトの「なぜ」。目的・対象ユーザー・主要機能・ビジネス目標・非ゴール）。
4. `aidlc-steering/tech.md` を記入する。**cloud profile は `agnostic`（既定）か `aws` を明示的に選んでもらい**、`cloud-profiles/<選択>.md` を参照する旨を記録する。
5. `aidlc-steering/structure.md` を記入する（ディレクトリ・命名・アーキ決定）。
6. 記入内容の要約をユーザーに提示して確認を取る。
7. 実行したやり取りの要点を `aidlc-docs/prompts.md` に追記する。

## 次の一手
初期化が済んだら `/aidlc-inception <達成したい意図>` に進む。
