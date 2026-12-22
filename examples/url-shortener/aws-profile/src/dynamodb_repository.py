"""DynamoDB アダプタ（cloud profile = aws）。

`LinkRepository`(port) の実体。ドメイン(shortlink.py)は不変で、ここだけ差し替える。
boto3 と AWS 認証が必要なため、本デモ（agnostic / InMemory）のテストでは実行しない。
"""

from __future__ import annotations

from typing import Optional

# ドメインと同じ ShortLink を使う（実運用では src/shortlink.py を import）
# from shortlink import ShortLink


class DynamoDbLinkRepository:
    """LinkRepository port の DynamoDB 実装。"""

    def __init__(self, table_name: str, table=None):
        if table is None:
            import boto3  # 遅延 import（未インストール環境を壊さない）

            table = boto3.resource("dynamodb").Table(table_name)
        self._table = table

    def save(self, link) -> None:
        self._table.put_item(
            Item={
                "code": link.code,
                "target_url": link.target_url,
                "clicks": int(link.clicks),
            }
        )

    def get(self, code: str):
        from shortlink import ShortLink  # 遅延 import

        item = self._table.get_item(Key={"code": code}).get("Item")
        if not item:
            return None
        return ShortLink(
            code=item["code"], target_url=item["target_url"], clicks=int(item["clicks"])
        )

    def increment_clicks(self, code: str) -> Optional[int]:
        """ADR-3: 原子的にクリックを加算（resolve の競合対策）。"""
        resp = self._table.update_item(
            Key={"code": code},
            UpdateExpression="ADD clicks :one",
            ExpressionAttributeValues={":one": 1},
            ConditionExpression="attribute_exists(code)",
            ReturnValues="UPDATED_NEW",
        )
        return int(resp["Attributes"]["clicks"])
