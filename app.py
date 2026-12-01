"""A tiny standard-library HTTP service for local container demos."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import parse_qs, urlsplit


class ServiceHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        request = urlsplit(self.path)

        if request.path == "/healthz":
            self._send_json(200, {"status": "ok"})
            return

        if request.path == "/api/hello":
            name = parse_qs(request.query, keep_blank_values=True).get(
                "name", ["World"]
            )[0].strip()
            if not name or len(name) > 80:
                self._send_json(
                    400, {"error": "name must be between 1 and 80 characters"}
                )
                return
            self._send_json(200, {"message": f"Hello, {name}!"})
            return

        self._send_json(404, {"error": "not found"})


def main():
    server = ThreadingHTTPServer(("0.0.0.0", 8000), ServiceHandler)
    print("Listening on 0.0.0.0:8000", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
