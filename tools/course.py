#!/usr/bin/env python3
"""Build and serve the Getting started with Git presentation.

The slides are written in Incan (slides/src/). This tool type-checks and compiles them, runs the native
program to render index.html, and copies the browser assets next to it in dist/. It does not render slides
itself.

    python3 tools/course.py build          # build dist/
    python3 tools/course.py serve [port]   # serve dist/ on 127.0.0.1 (default port 8767)
"""

from __future__ import annotations

import functools
import http.server
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / ".build"
DIST = ROOT / "dist"
BINARY = BUILD / "native" / "oven" / "release" / "main"


def compiler_env() -> dict[str, str]:
    """Keep compiler state inside this checkout."""
    return {**os.environ, "INCAN_HOME": str(BUILD / "incan-home"), "CARGO_TARGET_DIR": str(BUILD / "cargo")}


def build() -> None:
    """Compile the slides, render the document and assemble dist/ atomically."""
    compiler = os.environ.get("INCAN_BINARY", "incan")
    BUILD.mkdir(exist_ok=True)
    print(subprocess.check_output([compiler, "--version"], text=True).strip(), flush=True)
    env = compiler_env()
    subprocess.run([compiler, "check", "slides/src/main.incn"], cwd=ROOT, env=env, check=True)
    subprocess.run([compiler, "build", "slides/src/main.incn", ".build/native"], cwd=ROOT, env=env, check=True)
    document = subprocess.check_output([str(BINARY)], cwd=ROOT / "slides")
    with tempfile.TemporaryDirectory(prefix="course-", dir=BUILD) as temporary:
        site = Path(temporary) / "site"
        shutil.copytree(ROOT / "slides" / "web", site)
        shutil.copy2(ROOT / "LICENSE", site / "LICENSE")
        (site / "index.html").write_bytes(document)
        if DIST.exists():
            shutil.rmtree(DIST)
        shutil.move(str(site), DIST)
    slides = document.count(b'<section class="')
    print(f"Built dist/ with {slides} slides.")


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    """Serve without browser caching, so a rebuild shows up on the next reload."""

    def end_headers(self) -> None:
        """Add a no-store header to every response."""
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def serve(port: int) -> None:
    """Serve dist/ on this machine only."""
    if not (DIST / "index.html").exists():
        raise SystemExit("dist/ is missing: run `python3 tools/course.py build` first.")
    handler = functools.partial(NoCacheHandler, directory=str(DIST))
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Serving on http://127.0.0.1:{port}/ (Ctrl+C to stop)", flush=True)
        server.serve_forever()


def main() -> None:
    """Dispatch the build and serve commands."""
    if len(sys.argv) < 2 or sys.argv[1] not in {"build", "serve"}:
        raise SystemExit(__doc__)
    if sys.argv[1] == "build":
        build()
        return
    serve(int(sys.argv[2]) if len(sys.argv) > 2 else 8767)


if __name__ == "__main__":
    main()
