# examples/url-shortener — AI-DLC 一周サンプル

AI-DLC ツールキットを **サンプル Intent で一周**させた生成物一式（ドッグフーディング）。
3フェーズ（Inception → Construction → Operation）が意図→動くコード→運用設計まで機能することを示す。

- **Intent**: 社内向けの URL 短縮サービスを作る
- **cloud profile**: `agnostic`

## 中身
| フェーズ | 生成物 | 場所 |
|---|---|---|
| init | product / tech / structure | `aidlc-steering/` |
| Inception | User Stories・NFR・Risk・Unit・推奨Bolts | `aidlc-docs/story-artifacts`・`requirements` |
| Construction | ドメイン設計・論理設計＋ADR・コード・テスト | `aidlc-docs/design-artifacts`・`src`・`tests` |
| Operation | Deployment Unit・観測性・ロールアウト Runbook・IaC | `aidlc-docs/operations`・`infra` |

各フェーズの計画（`aidlc-docs/plans/*.md`）には**承認ログ**があり、承認ゲートの規律を示す。

## コードの動作確認
```
cd examples/url-shortener
python tests/test_shortlink.py      # または: python -m pytest -q tests/
```
→ 5/5 PASS（作成→解決・クリック計上・不正URL拒否・NotFound・コード一意性）。

## 注意
- `infra/` と Runbook は**生成物**。apply・本番デプロイは**人間**が実行する（AI は生成のみ）。
- これはサンプルであり、実運用の設定・秘密情報は含まない。
