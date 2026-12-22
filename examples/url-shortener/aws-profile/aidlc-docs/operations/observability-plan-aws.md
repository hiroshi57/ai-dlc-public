# 観測性・監視プラン: link-api（cloud profile = aws）

## SLI / SLO
| 指標（SLI） | 目標（SLO） | 計測（AWS） |
|---|---|---|
| 解決レイテンシ p95 | < 50ms | CloudWatch（Lambda Duration / API GW Latency） |
| 解決の可用性 | 99.9% | API GW 5xx 率 |

## メトリクス / ログ / トレース
- **メトリクス（CloudWatch）**: Lambda Invocations/Errors/Duration/Throttles、DynamoDB ThrottledRequests/ConsumedCapacity、API GW 4xx/5xx/Latency
- **ログ**: CloudWatch Logs（構造化・URL 全体は残さない）
- **トレース**: AWS X-Ray（API GW → Lambda → DynamoDB）

## アラート（CloudWatch Alarms）
| 条件 | 閾値 | 重大度 | 通知先 | 初動 |
|---|---|---|---|---|
| API GW 5xx 率 | > 1% / 5分 | 高 | SNS→当番 | Lambda ログ・DynamoDB スロットル確認 |
| Lambda Errors | > 0 継続 | 中 | SNS→当番 | 直近デプロイを確認・必要ならロールバック |
| DynamoDB Throttle | > 0 | 中 | SNS→当番 | 容量モード/ホットキー確認 |

## ダッシュボード
- CloudWatch Dashboard（作成/解決数・成功率・レイテンシ・スロットル）

## プレイブック連携
- 5xx 急増 → ロールバック判断（人間が承認・実行）
