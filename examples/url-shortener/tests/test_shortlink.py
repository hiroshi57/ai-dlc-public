"""リンク管理 Unit の単体テスト（US-001 / US-002 の受入基準）。

pytest でも、`python tests/test_shortlink.py` 単体でも実行可能。
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from shortlink import (  # noqa: E402
    InMemoryLinkRepository,
    InvalidUrlError,
    LinkService,
    NotFoundError,
)


def _service() -> LinkService:
    return LinkService(InMemoryLinkRepository())


def test_create_returns_code_and_resolves():
    svc = _service()
    code = svc.create_short_link("https://example.com/docs/very/long/path")
    assert isinstance(code, str) and len(code) == 7
    assert svc.resolve(code) == "https://example.com/docs/very/long/path"


def test_resolve_increments_clicks():
    svc = _service()
    code = svc.create_short_link("https://example.com")
    svc.resolve(code)
    svc.resolve(code)
    assert svc.clicks(code) == 2


def test_invalid_url_rejected():
    svc = _service()
    try:
        svc.create_short_link("ftp://example.com")
    except InvalidUrlError:
        pass
    else:
        raise AssertionError("InvalidUrlError が送出されるべき")


def test_resolve_unknown_raises_notfound():
    svc = _service()
    try:
        svc.resolve("missing")
    except NotFoundError:
        pass
    else:
        raise AssertionError("NotFoundError が送出されるべき")


def test_codes_are_unique():
    svc = _service()
    codes = {svc.create_short_link("https://example.com/" + str(i)) for i in range(50)}
    assert len(codes) == 50


if __name__ == "__main__":
    tests = [
        v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)
    ]
    passed = 0
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
        passed += 1
    print(f"\n{passed}/{len(tests)} passed")
