#!/usr/bin/env python3
"""Reusable, staleness-guarded deterministic Web runtime probe (Playwright).

Thin cross-project helper for static/SPA directories without a project-owned
Playwright test suite. Records a workspace source-tree SHA-256 hash alongside
headless desktop/mobile render checks so stale green lights after subsequent
code edits are rejected deterministically via `--verify-fresh`.

Boundary:
- Layer 2 deterministic runtime probe only (catches blank screens, console/page
  errors, failed requests, horizontal overflow, and stale evidence).
- Does NOT replace project-owned `@playwright/test` / `pytest-playwright`,
  contract-wiring review, or human domain Validation (`Verification != Validation`).
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import http.server
import json
import os
from pathlib import Path
import socketserver
import sys
import threading
from urllib.parse import quote

EXCLUDED_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "probe_out"}


def compute_tree_hash(work_dir: Path, extra_exclude: Path | None = None) -> str:
    """Compute a deterministic SHA-256 hash over relative paths and contents of work_dir."""
    h = hashlib.sha256()
    root = work_dir.resolve()
    excl = extra_exclude.resolve() if extra_exclude else None
    if excl is not None and excl == root:
        excl = None
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        base_dir = Path(dirpath)
        pruned: list[str] = []
        for d in sorted(dirnames):
            if d in EXCLUDED_DIRS:
                continue
            cand = (base_dir / d).resolve()
            if excl is not None and (cand == excl or cand.is_relative_to(excl)):
                continue
            pruned.append(d)
        dirnames[:] = pruned
        for fname in sorted(filenames):
            p = base_dir / fname
            resolved = p.resolve()
            if excl is not None and (resolved == excl or resolved.is_relative_to(excl)):
                continue
            files.append(p)
    for p in sorted(files, key=lambda item: item.relative_to(root).as_posix()):
        rel = p.relative_to(root).as_posix().encode("utf-8")
        h.update(rel + b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def serve_dir(directory: Path):
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(directory), **kwargs)

        def do_GET(self):
            if self.path == "/favicon.ico" and not (directory / "favicon.ico").exists():
                self.send_response(204)
                self.end_headers()
                return
            super().do_GET()

        def log_message(self, format, *args):
            pass

    server = socketserver.TCPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def find_entry(work_dir: Path, entry: str | None = None) -> str:
    if entry:
        normalized = entry.replace("\\", "/").lstrip("/")
        candidate = (work_dir / normalized).resolve()
        if not candidate.is_relative_to(work_dir.resolve()):
            raise ValueError(f"Entry path escapes work_dir: {entry}")
        return normalized
    if (work_dir / "index.html").exists():
        return "index.html"
    if (work_dir / "dist" / "index.html").exists():
        return "dist/index.html"
    htmls = sorted(work_dir.glob("*.html"))
    return htmls[0].name if htmls else "index.html"


def default_channel() -> str | None:
    return "msedge" if sys.platform == "win32" else None


def run_probe(work_dir: Path, out_dir: Path, entry: str | None = None, channel: str | None = None) -> dict:
    from playwright.sync_api import sync_playwright

    effective_channel = default_channel() if channel is None else (channel or None)

    work_dir = work_dir.resolve()
    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    entry_rel = find_entry(work_dir, entry)
    hash_before = compute_tree_hash(work_dir, extra_exclude=out_dir)
    result = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "work_dir": str(work_dir),
        "entry": entry_rel,
        "entry_exists": (work_dir / entry_rel).exists(),
        "source_tree_hash": hash_before,
        "tree_mutated_during_probe": False,
        "http_status": None,
        "console_errors": [],
        "page_errors": [],
        "failed_requests": [],
        "desktop_overflow": True,
        "mobile_overflow": True,
        "body_text_len": 0,
        "canvas_count": 0,
        "svg_count": 0,
        "interaction_changed_screen": False,
        "validation_passed": False,
    }
    if not result["entry_exists"]:
        (out_dir / "probe.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        return result

    srv, port = serve_dir(work_dir)
    url = f"http://127.0.0.1:{port}/{quote(entry_rel, safe='/')}"
    try:
        with sync_playwright() as p:
            launch_kwargs = {"headless": True}
            if effective_channel:
                launch_kwargs["channel"] = effective_channel
            browser = p.chromium.launch(**launch_kwargs)
            ctx = browser.new_context(viewport={"width": 1280, "height": 800})
            page = ctx.new_page()
            page.on("console", lambda msg: result["console_errors"].append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda err: result["page_errors"].append(str(err)))
            page.on("requestfailed", lambda req: result["failed_requests"].append(req.url))

            resp = page.goto(url, wait_until="networkidle", timeout=15000)
            result["http_status"] = resp.status if resp else None
            page.wait_for_timeout(350)

            desktop_png = out_dir / "desktop.png"
            page.screenshot(path=desktop_png)
            b_before = desktop_png.read_bytes()

            metrics = page.evaluate(
                """() => ({
                    scrollWidth: document.documentElement.scrollWidth,
                    innerWidth: window.innerWidth,
                    canvasCount: document.querySelectorAll('canvas').length,
                    svgCount: document.querySelectorAll('svg').length,
                    bodyTextLen: (document.body && document.body.innerText || '').trim().length
                })"""
            )
            result["desktop_overflow"] = metrics["scrollWidth"] > metrics["innerWidth"]
            result["canvas_count"] = metrics["canvasCount"]
            result["svg_count"] = metrics["svgCount"]
            result["body_text_len"] = metrics["bodyTextLen"]

            # Neutral click probe on visible buttons
            try:
                btns = page.locator("button:visible")
                if btns.count() > 0:
                    btns.first.click(timeout=2000)
                    page.wait_for_timeout(200)
            except Exception as exc:  # noqa: BLE001
                result["interaction_error"] = str(exc)

            inter_png = out_dir / "interactive.png"
            page.screenshot(path=inter_png)
            result["interaction_changed_screen"] = inter_png.read_bytes() != b_before
            ctx.close()

            # Mobile viewport check (390x844)
            mctx = browser.new_context(viewport={"width": 390, "height": 844})
            mpage = mctx.new_page()
            mpage.on("console", lambda msg: result["console_errors"].append(msg.text) if msg.type == "error" else None)
            mpage.on("pageerror", lambda err: result["page_errors"].append(str(err)))
            mpage.on("requestfailed", lambda req: result["failed_requests"].append(req.url))
            mpage.goto(url, wait_until="networkidle", timeout=15000)
            mpage.wait_for_timeout(250)
            m_metrics = mpage.evaluate(
                "() => ({ scrollWidth: document.documentElement.scrollWidth, innerWidth: window.innerWidth })"
            )
            result["mobile_overflow"] = m_metrics["scrollWidth"] > m_metrics["innerWidth"]
            mpage.screenshot(path=out_dir / "mobile.png")
            mctx.close()
            browser.close()
    finally:
        srv.shutdown()
        srv.server_close()

    hash_after = compute_tree_hash(work_dir, extra_exclude=out_dir)
    result["tree_mutated_during_probe"] = hash_after != hash_before
    has_visual_content = result["body_text_len"] > 0 or result["canvas_count"] > 0 or result["svg_count"] > 0
    result["validation_passed"] = (
        result["entry_exists"]
        and result["http_status"] == 200
        and not result["console_errors"]
        and not result["page_errors"]
        and not result["failed_requests"]
        and not result["desktop_overflow"]
        and not result["mobile_overflow"]
        and not result["tree_mutated_during_probe"]
        and has_visual_content
    )
    (out_dir / "probe.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def verify_freshness(work_dir: Path, probe_json: Path) -> tuple[bool, str]:
    """Ensure probe.json passed AND matches the current workspace source-tree SHA-256."""
    if not probe_json.is_file():
        return False, f"探针证据不存在: {probe_json}"
    try:
        data = json.loads(probe_json.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return False, f"探针证据 JSON 损坏或不可读: {exc}"
    if not isinstance(data, dict) or not data.get("validation_passed"):
        return False, "探针结果未通过 (validation_passed=False)"
    recorded = data.get("source_tree_hash", "")
    resolved_probe = probe_json.resolve()
    excl = resolved_probe.parent if resolved_probe.parent != work_dir.resolve() else resolved_probe
    current = compute_tree_hash(work_dir, extra_exclude=excl)
    if not recorded or recorded != current:
        return False, f"证据已过期（源码在探针后被修改：{recorded[:12]} != {current[:12]}）"
    return True, f"证据新鲜且有效 (hash={current[:12]})"


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Staleness-guarded deterministic Web runtime probe")
    parser.add_argument("work_dir", type=Path, help="Web project directory")
    parser.add_argument("--out", type=Path, default=None, help="Probe output directory (default: work_dir/probe_out)")
    parser.add_argument("--entry", default=None, help="Relative path to entry HTML")
    parser.add_argument("--channel", default=None, help="Playwright browser channel (e.g. msedge, chrome; default: msedge on Windows, bundled chromium elsewhere)")
    parser.add_argument("--verify-fresh", type=Path, default=None, help="Only verify whether probe.json passed and matches current source-tree hash")
    args = parser.parse_args(argv)

    if args.verify_fresh:
        ok, msg = verify_freshness(args.work_dir, args.verify_fresh)
        print(f"[{'PASS' if ok else 'FAIL'}] {msg}")
        return 0 if ok else 1

    out_dir = args.out or (args.work_dir / "probe_out")
    res = run_probe(args.work_dir, out_dir, entry=args.entry, channel=args.channel)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res["validation_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
