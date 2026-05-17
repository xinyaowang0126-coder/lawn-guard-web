from __future__ import annotations

import functools
import http.server
import os
import socketserver
import webbrowser
from pathlib import Path


PORT = 8060
ROOT = Path(__file__).resolve().parent


class GodotWebHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".wasm": "application/wasm",
        ".pck": "application/octet-stream",
        ".js": "text/javascript",
    }

    def end_headers(self) -> None:
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cross-Origin-Resource-Policy", "cross-origin")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main() -> None:
    handler = functools.partial(GodotWebHandler, directory=str(ROOT))
    for port in range(PORT, PORT + 20):
        try:
            with socketserver.TCPServer(("127.0.0.1", port), handler) as httpd:
                url = f"http://127.0.0.1:{port}/index.html"
                print(f"Serving Lawn Guard Web build at {url}")
                print("Keep this window open while playing. Press Ctrl+C to stop.")
                if os.environ.get("LAWN_GUARD_NO_BROWSER") != "1":
                    webbrowser.open(url)
                httpd.serve_forever()
        except OSError:
            continue
        break


if __name__ == "__main__":
    main()
