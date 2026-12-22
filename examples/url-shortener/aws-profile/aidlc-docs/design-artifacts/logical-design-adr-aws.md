# 論理設計 & ADR: リンク管理（cloud profile = aws）

## 論理設計の概要（AWS マッピング）
```
Client → API Gateway (HTTP API) → Lambda(link-api) → DynamoDB(shortlinks)
```
- API 層（Bolt-2）は API Gateway + Lambda に対応。`LinkService` はそのまま Lambda 上で動く。
- `LinkRepository`(port) の実体を **DynamoDB アダプタ** に差し替える（`src/dynamodb_repository.py`）。
- ドメイン（`shortlink.py`）は不変。Well-Architected に沿って判断。

## cloud profile へのマッピング
- **profile**: `aws`（`cloud-profiles/aws.md` 準拠）
- コンピュート: Lambda / データ: DynamoDB / API: API Gateway HTTP API。

---

## ADR-2: ストアに DynamoDB を採用
- **Status**: 承認
- **Context**: NFR「解決 p95 < 50ms」「可用性 99.9%」。KV アクセスが主。
- **Decision**: DynamoDB（PK=code、On-Demand）を `LinkRepository` の実体にする。
- **Alternatives**: RDS（却下: KV 用途に重い）／ElastiCache（却下: 永続性）。
- **Consequences**: 低レイテンシ・従量課金。アクセスパターンを PK に固定。
- **承認**: 2026-12-22 ／ 運用者

## ADR-3: クリック計上を原子的 UpdateItem にする
- **Status**: 承認
- **Context**: resolve が get→+1→save だと同時アクセスで競合（NFR 正確性）。
- **Decision**: DynamoDB `UpdateItem` の `ADD clicks :one` で原子的に加算する。
- **Consequences**: 競合に強い。アダプタ側で resolve 用の原子更新 API を追加（ドメインは不変）。
- **承認**: 2026-12-22 ／ 運用者
