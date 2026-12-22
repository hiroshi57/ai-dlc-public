# ドメイン設計（DDD）: リンク管理

> インフラ非依存。cloud profile に依存しない。

## 境界づけられたコンテキスト
短縮リンクのライフサイクル（作成・解決・クリック計上）に閉じる。

## 集約（Aggregates）
- **ShortLink**（集約ルート: ShortLink）: 不変条件 = target_url は有効な http/https、code は一意、clicks ≥ 0。

## エンティティ / 値オブジェクト
| 種別 | 名前 | 属性 | 役割 |
|---|---|---|---|
| 集約ルート | ShortLink | code, target_url, clicks | 短縮リンク1件 |
| 値オブジェクト | ShortCode | value(7桁 base62) | 一意な短縮コード |
| 値オブジェクト | TargetUrl | value | 検証済みの遷移先 |

## ドメインイベント
- LinkCreated: 短縮リンクが作られた
- LinkResolved: 解決されクリックが +1

## リポジトリ / ファクトリ
- **リポジトリ（port）**: LinkRepository.save(link) / get(code) -> ShortLink | None
- **ファクトリ**: ShortLink.create(target_url, code_generator) で検証とコード採番

## 人間確認
- 重複 URL の扱い・期限（未確定・Product Owner 判断）。
