"""Tiny stdlib HTTP server: serves the UI and a JSON API."""

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from splitbill.core import bill_summary, format_money

STATIC_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, content_type="application/json"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/split":
            q = parse_qs(parsed.query)
            try:
                subtotal = float(q.get("subtotal", ["0"])[0])
                tip = float(q.get("tip", ["0"])[0])
                people = int(q.get("people", ["1"])[0])
                discount = float(q.get("discount", ["0"])[0])
                round_up = q.get("round_up", ["false"])[0].lower() in ("true", "1", "yes", "on")
                result = bill_summary(subtotal, tip, people, discount, round_up=round_up)
                result["formatted"] = {k: format_money(v) for k, v in result.items() if isinstance(v, (int, float))}
                self._send(200, json.dumps(result))
            except (ValueError, ZeroDivisionError) as exc:
                self._send(400, json.dumps({"error": str(exc)}))
            return
        if parsed.path in ("/", "/index.html"):
            with open(os.path.join(STATIC_DIR, "index.html"), "rb") as f:
                self._send(200, f.read(), "text/html")
            return
        self._send(404, json.dumps({"error": "not found"}))


def main():
    port = int(os.environ.get("PORT", "8080"))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
