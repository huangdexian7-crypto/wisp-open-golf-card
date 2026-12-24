#!/usr/bin/env python3
"""Wisp Open Golf Card — local server and integrity check.

Usage:
    python3 main.py            # serve game/ at http://127.0.0.1:8766
    python3 main.py --port N   # serve on a custom port
    python3 main.py --check    # validate the bundle and exit (no server)
"""

from __future__ import annotations

import argparse
import functools
import http.server
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
GAME_DIR = ROOT / "game"
REQUIRED = [
    "LICENSE",
    "README.md",
    "main.py",
    "game/index.html",
    "transcripts/session.md",
]
# Markers that must exist in the single-file game for it to be playable.
HTML_MARKERS = ["<canvas", "requestAnimationFrame", "Wisp Open Golf Card", "HOLES"]


def check() -> int:
    """Verify every required file exists and the game HTML is intact."""
    problems: list[str] = []
    for rel in REQUIRED:
        path = ROOT / rel
        if not path.is_file() or path.stat().st_size == 0:
            problems.append(f"missing or empty: {rel}")
    index = GAME_DIR / "index.html"
    if index.is_file():
        html = index.read_text(encoding="utf-8")
        for marker in HTML_MARKERS:
            if marker not in html:
                problems.append(f"game/index.html is missing marker: {marker!r}")
        if "http://" in html or "https://" in html:
            problems.append("game/index.html references external resources")
    if problems:
        print("CHECK FAILED")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"CHECK OK: {len(REQUIRED)} files present, game is self-contained")
    return 0


def serve(port: int) -> int:
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(GAME_DIR)
    )
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Serving Wisp Open Golf Card at http://127.0.0.1:{port}")
        print("Press Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8766, help="port to serve on")
    parser.add_argument(
        "--check", action="store_true", help="validate files and exit"
    )
    args = parser.parse_args(argv)
    if args.check:
        return check()
    if check() != 0:
        return 1
    return serve(args.port)


if __name__ == "__main__":
    sys.exit(main())
