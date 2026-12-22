# AWS プロファイルでの一周（サービスマッピング確認）

`aidlc-steering/tech.md` の cloud profile を `agnostic` → **`aws`** に切り替えたときに何が変わるかを示す。
**ドメイン（`src/shortlink.py`）は不変**。変わるのは Construction の**論理設計**と Operation の**成果物**だけ。

## サービスマッピング（agnostic → aws）
| 論理要素 | agnostic | aws |
|---|---|---|
| API 層（Bolt-2） | 標準ライブラリ HTTP | **API Gateway (HTTP API) → Lambda** |
| ユースケース実行 | プロセス内 `LinkService` | **Lambda 関数**（同じ `LinkService`） |
| `LinkRepository`（port）の実体 | `InMemoryLinkRepository` | **`DynamoDbLinkRepository`（DynamoDB）** |
| クリック計上 | オブジェクト更新 | **DynamoDB `UpdateItem ADD`（原子的）** |
| IaC | Dockerfile | **Terraform（Lambda+DynamoDB+API GW）** |
| 監視 | 汎用 SLI/SLO | **CloudWatch メトリクス/アラーム・X-Ray** |

## 中身
- `aidlc-docs/design-artifacts/logical-design-adr-aws.md` — AWS 論理設計＋ADR
- `src/dynamodb_repository.py` — `LinkRepository` の DynamoDB アダプタ（boto3・本デモでは実行しない）
- `aidlc-docs/operations/*-aws.md` — Deployment Unit・観測性・Runbook（AWS）
- `infra/main.tf` — Terraform スケッチ（**apply は人間**）

> ポイント: ポート/アダプタ設計により、**ドメインとテストはそのまま**で、ストアと配備だけを AWS に差し替えられる。
