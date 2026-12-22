# examples/url-shortener — AI-DLC 一周サンプル

AI-DLC ツールキットを **サンプル Intent で一周**させた生成物一式（ドッグフーディング）。
3フェーズ（Inception → Construction → Operation）が意図→動くコード→運用設計まで機能することを示す。

- **Intent**: 社内向けの URL 短縮サービスを作る
- **cloud profile**: `agnostic`（AWS 版は `aws-profile/` 参照）

## 中身
| フェーズ | 生成物 | 場所 |
|---|---|---|
| init | product / tech / structure | `aidlc-steering/` |
| Inception | User Stories・NFR・Risk・Unit・推奨Bolts | `aidlc-docs/story-artifacts`・`requirements` |
| Construction (Bolt-1) | ドメイン設計・論理設計＋ADR・`src/shortlink.py`・テスト | `aidlc-docs/design-artifacts`・`src`・`tests` |
| Construction (Bolt-2) | HTTP API `src/api.py`・`tests/test_api.py` | `src`・`tests` |
| Operation | Deployment Unit・観測性・ロールアウト Runbook・IaC | `aidlc-docs/operations`・`infra` |

各フェーズの計画（`aidlc-docs/plans/*.md`）には**承認ログ**があり、承認ゲートの規律を示す。

## Bolt-2: HTTP API（外部依存ゼロ）
- `POST /links` `{"url": "..."}` → 201 `{"code","short"}`
- `GET /<code>` → 302（元 URL へリダイレクト・クリック +1）
- `GET /api/links/<code>/clicks` → 200 `{"clicks": n}`

ローカル起動: `PORT=8080 python src/api.py`

## コードの動作確認
```
cd examples/url-shortener
python tests/test_shortlink.py      # ドメイン 5/5
python tests/test_api.py            # API 4/4
python -m pytest -q tests/          # 全体 9/9
```

## AWS プロファイルでの一周
`aws-profile/` に、cloud profile を `aws` に切り替えたときの**サービスマッピング**を同梱:
API Gateway → Lambda → DynamoDB、`LinkRepository` の DynamoDB アダプタ、Terraform スケッチ。
**ドメイン（`src/shortlink.py`）は不変**で、論理設計・ストア・配備だけが変わる。詳細は `aws-profile/README.md`。

## 注意
- `infra/` と Runbook は**生成物**。apply・本番デプロイは**人間**が実行する（AI は生成のみ）。
- これはサンプルであり、実運用の設定・秘密情報は含まない。
