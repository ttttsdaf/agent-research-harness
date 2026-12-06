"""End-to-end & fault-injection tests for tools/web_runtime_probe.py."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import web_runtime_probe

HAS_PLAYWRIGHT = importlib.util.find_spec("playwright") is not None


class WebRuntimeProbeTests(unittest.TestCase):
    def test_verify_freshness_offline_hash_guard(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            work = Path(tmpdir) / "site"
            out = work / "probe_out"
            work.mkdir()
            out.mkdir()
            index = work / "index.html"
            index.write_text("<h1>Hello</h1>", encoding="utf-8")
            h = web_runtime_probe.compute_tree_hash(work, extra_exclude=out)
            probe_json = out / "probe.json"
            probe_json.write_text(
                json.dumps({"validation_passed": True, "source_tree_hash": h}),
                encoding="utf-8",
            )
            ok, _ = web_runtime_probe.verify_freshness(work, probe_json)
            self.assertTrue(ok)
            index.write_text("<h1>Edited</h1>", encoding="utf-8")
            ok_after, _ = web_runtime_probe.verify_freshness(work, probe_json)
            self.assertFalse(ok_after)

    @unittest.skipUnless(HAS_PLAYWRIGHT, "playwright not installed in this environment")
    def test_valid_page_passes_and_source_edit_invalidates_freshness(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            work = Path(tmpdir) / "site"
            out = Path(tmpdir) / "out"
            work.mkdir()
            index = work / "index.html"
            index.write_text(
                "<!doctype html><html><body style='margin:0'>"
                "<h1 id='title'>Ready</h1>"
                "<button onclick=\"document.getElementById('title').textContent='Clicked'\">Go</button>"
                "</body></html>",
                encoding="utf-8",
            )
            res = web_runtime_probe.run_probe(work, out)
            self.assertTrue(res["validation_passed"], res)
            self.assertTrue(res["interaction_changed_screen"])

            ok, _ = web_runtime_probe.verify_freshness(work, out / "probe.json")
            self.assertTrue(ok)

            # Fault injection: modify source AFTER probe -> stale evidence must be rejected
            index.write_text("<!doctype html><html><body>Changed after probe</body></html>", encoding="utf-8")
            ok_after, msg = web_runtime_probe.verify_freshness(work, out / "probe.json")
            self.assertFalse(ok_after)
            self.assertIn("过期", msg)

    @unittest.skipUnless(HAS_PLAYWRIGHT, "playwright not installed in this environment")
    def test_custom_out_inside_work_dir_does_not_self_pollute_hash(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            work = Path(tmpdir) / "site"
            out = work / "custom_artifacts"
            work.mkdir()
            (work / "index.html").write_text(
                "<!doctype html><html><body><h1>Self-contained</h1></body></html>",
                encoding="utf-8",
            )
            res = web_runtime_probe.run_probe(work, out)
            self.assertFalse(res["tree_mutated_during_probe"])
            self.assertTrue(res["validation_passed"], res)
            ok, msg = web_runtime_probe.verify_freshness(work, out / "probe.json")
            self.assertTrue(ok, msg)

    @unittest.skipUnless(HAS_PLAYWRIGHT, "playwright not installed in this environment")
    def test_runtime_js_error_fails_validation(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            work = Path(tmpdir) / "broken"
            out = Path(tmpdir) / "out"
            work.mkdir()
            (work / "index.html").write_text(
                "<!doctype html><html><body><h1>Broken</h1>"
                "<script>window.nonExistentFn();</script></body></html>",
                encoding="utf-8",
            )
            res = web_runtime_probe.run_probe(work, out)
            self.assertFalse(res["validation_passed"])
            self.assertTrue(res["page_errors"])


if __name__ == "__main__":
    unittest.main()
