"""HTTP API 層（Bolt-2）の単体テスト。標準ライブラリのみ。

pytest でも `python tests/test_api.py` 単体でも実行可能。
"""

import contextlib
import json
import os
import sys
import threading
import urllib.error
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from api import make_server  # noqa: E402


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # 302 を追わず HTTPError にする


@contextlib.contextmanager
def running_server():
    server, service = make_server()
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    try:
        yield server.server_address[1]
    finally:
        server.shutdown()


def _req(port, method, path, body=None):
    url = f"http://127.0.0.1:{port}{path}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        url, data=data, method=method, headers={"Content-Type": "application/json"}
    )
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        resp = opener.open(req, timeout=5)
        return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()


def test_create_returns_201_and_code():
    with running_server() as port:
        status, _, body = _req(port, "POST", "/links", {"url": "https://example.com/a"})
        assert status == 201
        payload = json.loads(body)
        assert len(payload["code"]) == 7
        assert payload["short"] == "/" + payload["code"]


def test_resolve_redirects_and_counts_clicks():
    with running_server() as port:
        _, _, body = _req(port, "POST", "/links", {"url": "https://example.com/doc"})
        code = json.loads(body)["code"]
        status, headers, _ = _req(port, "GET", "/" + code)
        assert status == 302
        assert headers["Location"] == "https://example.com/doc"
        _req(port, "GET", "/" + code)
        status, _, body = _req(port, "GET", f"/api/links/{code}/clicks")
        assert status == 200
        assert json.loads(body)["clicks"] == 2


def test_invalid_url_returns_400():
    with running_server() as port:
        status, _, _ = _req(port, "POST", "/links", {"url": "ftp://x"})
        assert status == 400


def test_unknown_code_returns_404():
    with running_server() as port:
        status, _, _ = _req(port, "GET", "/missing")
        assert status == 404


if __name__ == "__main__":
    tests = [
        v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)
    ]
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
    print(f"\n{len(tests)}/{len(tests)} passed")
