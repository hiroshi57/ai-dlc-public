# infra（IaC 生成物）

> `/aidlc-operation` が生成。**apply・デプロイは人間が実行**（AI は生成のみ）。

- `Dockerfile` — link-api のコンテナイメージ定義（agnostic）。
- 本番 / staging への apply、イメージの push、デプロイは `aidlc-docs/operations/rollout-runbook.md` に沿って**人間**が行う。
- cloud profile を `aws` にする場合は、関数（Lambda）＋ DynamoDB アダプタ等に対応する IaC（CDK/Terraform）へ差し替える。
