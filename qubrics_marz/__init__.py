"""Serve the QUBRICS fork of Marz locally.

    qubrics-marz                 # -> http://localhost:8080, opens the browser
    qubrics-marz --port 8081 --no-browser

Marz (https://github.com/Samreay/Marz, Samuel Hinton, modified MIT
licence, see app/README_UPSTREAM.md) is a client-side web app, so all it
needs is a static file server: Python's own ``http.server``. Spectra are
read by the browser; nothing is uploaded anywhere.

The QUBRICS fork extends the redshift range from z = 5 to z = 6.5 and makes
the redshift step buttons coarser (0.001).
"""
from __future__ import annotations

import argparse
import functools
import http.server
import threading
import webbrowser
from pathlib import Path

__version__ = "1.0.0"
APP_DIR = Path(__file__).parent / "app"


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):  # noqa: A002 - stdlib signature
        pass


def serve(port: int = 8080, open_browser: bool = True, host: str = "127.0.0.1",
          hint: str = "Load Marz_*.fits files with the file picker or drag & drop.") -> None:
    """Serve Marz until Ctrl-C. Bound to localhost only by default."""
    if not (APP_DIR / "index.html").exists():
        raise FileNotFoundError(f"Marz web app not found in {APP_DIR} (broken installation?)")
    handler = functools.partial(_QuietHandler, directory=str(APP_DIR))
    try:
        server = http.server.ThreadingHTTPServer((host, port), handler)
    except OSError as exc:
        raise RuntimeError(f"Port {port} is busy (Marz already running?). Try --port {port + 1}.") from exc
    url = f"http://localhost:{port}/"
    print(f"Marz (z <= 6.5) running at {url}  -- press Ctrl-C to stop")
    if hint:
        print(hint)
    if open_browser:
        threading.Timer(0.5, webbrowser.open, args=(url,)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nMarz stopped.")
    finally:
        server.server_close()


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="qubrics-marz", description="Run the QUBRICS fork of Marz (z <= 6.5) locally.")
    p.add_argument("--port", type=int, default=8080)
    p.add_argument("--no-browser", action="store_true", help="do not open a browser tab")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    args = p.parse_args(argv)
    try:
        serve(port=args.port, open_browser=not args.no_browser)
    except (FileNotFoundError, RuntimeError) as exc:
        print(f"ERROR: {exc}")
        return 2
    return 0
