"""リンク管理 Unit — ドメイン＋サービス（インフラ非依存）。

AI-DLC デモ（Construction フェーズの生成物）。cloud profile=agnostic。
ストアは LinkRepository(port) 経由。実体は差し替え可能。
"""

from __future__ import annotations

import secrets
from dataclasses import dataclass, field
from typing import Optional, Protocol

_ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
_CODE_LEN = 7


class InvalidUrlError(ValueError):
    """target_url が http/https でないときに送出。"""


class NotFoundError(KeyError):
    """短縮コードが存在しないときに送出。"""


def _is_valid_url(url: str) -> bool:
    return isinstance(url, str) and (
        url.startswith("http://") or url.startswith("https://")
    )


def _generate_code() -> str:
    return "".join(secrets.choice(_ALPHABET) for _ in range(_CODE_LEN))


@dataclass
class ShortLink:
    """集約ルート: 短縮リンク1件。"""

    code: str
    target_url: str
    clicks: int = 0

    @staticmethod
    def create(target_url: str, code: str) -> "ShortLink":
        if not _is_valid_url(target_url):
            raise InvalidUrlError(f"invalid url: {target_url!r}")
        return ShortLink(code=code, target_url=target_url)

    def register_click(self) -> None:
        self.clicks += 1


class LinkRepository(Protocol):
    """ポート: ストアの抽象。アダプタで差し替える。"""

    def save(self, link: ShortLink) -> None: ...
    def get(self, code: str) -> Optional[ShortLink]: ...


@dataclass
class InMemoryLinkRepository:
    """アダプタ（デモ）: メモリ上の KV。"""

    _store: dict[str, ShortLink] = field(default_factory=dict)

    def save(self, link: ShortLink) -> None:
        self._store[link.code] = link

    def get(self, code: str) -> Optional[ShortLink]:
        return self._store.get(code)


class LinkService:
    """ユースケース: 作成・解決。"""

    def __init__(self, repo: LinkRepository):
        self._repo = repo

    def create_short_link(self, target_url: str) -> str:
        # 一意なコードを採番（衝突時は再生成）
        for _ in range(5):
            code = _generate_code()
            if self._repo.get(code) is None:
                link = ShortLink.create(target_url, code)
                self._repo.save(link)
                return code
        raise RuntimeError("could not allocate a unique code")

    def resolve(self, code: str) -> str:
        link = self._repo.get(code)
        if link is None:
            raise NotFoundError(code)
        link.register_click()
        self._repo.save(link)
        return link.target_url

    def clicks(self, code: str) -> int:
        link = self._repo.get(code)
        if link is None:
            raise NotFoundError(code)
        return link.clicks
