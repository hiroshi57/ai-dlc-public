"""リンク管理 Unit — HTTP API 層（Bolt-2）。

標準ライブラリのみ（外部依存ゼロ）。LinkService をポート越しに公開する。
- POST /links            {"url": "..."} -> 201 {"code","short"}
- GET  /<code>           -> 302 Location: 元URL（クリック +1）
- GET  /api/links/<code>/clicks -> 200 {"clicks": n}
"""

from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from shortlink import (
    InMemoryLinkRepository,
    InvalidUrlError,
    LinkService,
    NotFoundError,
)


def build_handler(service: LinkService):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # 静かにする
            pass

        def _send(self, status, payload=None, headers=None):
            self.send_response(status)
            for k, v in (headers or {}).items():
                self.send_header(k, v)
            body = b""
            if payload is not None:
                body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if body:
                self.wfile.write(body)

        def do_POST(self):
            if urlparse(self.path).path != "/links":
                return self._send(404, {"error": "not found"})
            length = int(self.headers.get("Content-Length", "0") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            try:
                data = json.loads(raw or b"{}")
            except ValueError:
                return self._send(400, {"error": "invalid json"})
            try:
                code = service.create_short_link((data or {}).get("url", ""))
            except InvalidUrlError:
                return self._send(400, {"error": "invalid url"})
            return self._send(201, {"code": code, "short": f"/{code}"})

        def do_GET(self):
            path = urlparse(self.path).path
            if path.startswith("/api/links/") and path.endswith("/clicks"):
                code = path[len("/api/links/") : -len("/clicks")]
                try:
                    return self._send(200, {"clicks": service.clicks(code)})
                except NotFoundError:
                    return self._send(404, {"error": "not found"})
            code = path.lstrip("/")
            if not code:
                return self._send(404, {"error": "not found"})
            try:
                target = service.resolve(code)
            except NotFoundError:
                return self._send(404, {"error": "not found"})
            return self._send(302, None, {"Location": target})

    return Handler


def make_server(
    host: str = "127.0.0.1", port: int = 0, service: LinkService | None = None
):
    service = service or LinkService(InMemoryLinkRepository())
    return ThreadingHTTPServer((host, port), build_handler(service)), service


if __name__ == "__main__":  # コンテナ/ローカル起動
    port = int(os.environ.get("PORT", "8080"))
    server, _ = make_server("0.0.0.0", port)
    print(f"link-api listening on :{port}")
    server.serve_forever()
