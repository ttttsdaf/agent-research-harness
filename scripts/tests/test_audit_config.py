"""Unit tests for scripts/audit_config.py and released Antigravity artifacts."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import audit_config  # noqa: E402


class AuditConfigTests(unittest.TestCase):
    def test_release_instructions_and_agents_validate_cleanly(self) -> None:
        for suffix in ("", ".zh-CN"):
            with self.subTest(variant=suffix or "en"):
                with tempfile.TemporaryDirectory() as tmp:
                    cfg = Path(tmp)
                    (cfg / "rules").mkdir()
                    (cfg / "agents").mkdir()

                    for src in (REPO_ROOT / "instructions" / f"antigravity{suffix}").glob("*.md"):
                        (cfg / "rules" / src.name).write_text(
                            src.read_text(encoding="utf-8"), encoding="utf-8"
                        )
                    for src in (REPO_ROOT / "agents" / f"antigravity{suffix}").glob("*.md"):
                        (cfg / "agents" / src.name).write_text(
                            src.read_text(encoding="utf-8"), encoding="utf-8"
                        )

                    mcp_example = (
                        REPO_ROOT / "configs" / "antigravity" / "mcp_config.example.json"
                    ).read_text(encoding="utf-8")
                    (cfg / "mcp_config.json").write_text(mcp_example, encoding="utf-8")

                    report = audit_config.run_audit(cfg)
                    self.assertEqual(report.errors, [])
                    self.assertEqual(report.warnings, [])
                    self.assertEqual(report.exit_code, 0)
                    self.assertLess(report.always_on_tokens, audit_config.DEFAULT_WARN_TOKENS)

    def test_utf8_bom_markdown_passes_and_bom_json_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp)
            (cfg / "rules").mkdir()
            (cfg / "rules" / "bom.md").write_text(
                "---\ntrigger: always_on\n---\n\n# BOM Rule\n",
                encoding="utf-8-sig",
            )
            (cfg / "mcp_config.json").write_text(
                json.dumps(
                    {
                        "mcpServers": {
                            "exa": {
                                "tools": {
                                    "web_search_exa": {"eager": True},
                                    "web_fetch_exa": {"eager": True},
                                }
                            }
                        }
                    }
                ),
                encoding="utf-8-sig",
            )
            report = audit_config.run_audit(cfg)
            self.assertEqual(report.exit_code, 1)
            self.assertTrue(any("UTF-8 BOM detected in mcp_config.json" in e for e in report.errors))

    def test_missing_trigger_frontmatter_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp)
            (cfg / "rules").mkdir()
            (cfg / "rules" / "bad-rule.md").write_text("# No frontmatter\nAlways do X.\n", encoding="utf-8")

            report = audit_config.run_audit(cfg)
            self.assertEqual(report.exit_code, 1)
            self.assertTrue(any("silent skip risk" in err for err in report.errors))

    def test_lazy_exa_tools_emit_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp)
            (cfg / "mcp_config.json").write_text(
                json.dumps(
                    {
                        "mcpServers": {
                            "exa": {
                                "serverUrl": "https://mcp.exa.ai/mcp?dynamicHighlights=true",
                                "headers": {"x-api-key": "YOUR_DUMMY_KEY_DO_NOT_PRINT"},
                            }
                        }
                    }
                ),
                encoding="utf-8",
            )
            report = audit_config.run_audit(cfg)
            self.assertEqual(report.exit_code, 0)
            self.assertTrue(any("eager: true" in w for w in report.warnings))
            joined = "\n".join(report.infos + report.warnings + report.errors)
            self.assertNotIn("YOUR_DUMMY_KEY_DO_NOT_PRINT", joined)

    def test_token_budget_warning_and_invalid_hook_event(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp)
            (cfg / "rules").mkdir()
            (cfg / "rules" / "big.md").write_text(
                "---\ntrigger: always_on\n---\n\n" + ("word " * 200),
                encoding="utf-8",
            )
            (cfg / "hooks.json").write_text(
                json.dumps({"bad": {"InvalidEvent": [{"command": "python -V"}]}}),
                encoding="utf-8",
            )
            report = audit_config.run_audit(cfg, warn_tokens=50, max_tokens=5000)
            self.assertEqual(report.exit_code, 1)
            self.assertTrue(any("Context Rot" in w for w in report.warnings))
            self.assertTrue(any("Unsupported hook event" in e for e in report.errors))

    def test_workspace_skills_paths_and_malformed_json_types(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg = root / "cfg"
            ws = root / "ws"
            cfg.mkdir()
            (ws / ".agents").mkdir(parents=True)
            (cfg / "config.json").write_text("[]", encoding="utf-8")
            (cfg / "mcp_config.json").write_text(
                json.dumps({"mcpServers": {"exa": {"tools": None}}}),
                encoding="utf-8",
            )
            (ws / ".agents" / "skills.json").write_text(
                json.dumps(
                    {
                        "entries": [
                            {"path": "~\\skills"},
                            {"path": "/abs/skills"},
                        ]
                    }
                ),
                encoding="utf-8",
            )
            report = audit_config.run_audit(cfg, workspace_root=ws)
            self.assertEqual(report.exit_code, 1)
            self.assertTrue(any("Expected JSON object in config.json" in e for e in report.errors))
            self.assertTrue(any("~\\skills" in e for e in report.errors))
            self.assertTrue(any("/abs/skills" in e for e in report.errors))

    def test_relative_hook_script_without_dot_prefix(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp)
            (cfg / "scripts").mkdir()
            script = cfg / "scripts" / "hook.py"
            script.write_text("print('ok')\n", encoding="utf-8")
            (cfg / "hooks.json").write_text(
                json.dumps({"ok_hook": {"SessionStart": [{"command": "scripts/hook.py"}]}}),
                encoding="utf-8",
            )
            report = audit_config.run_audit(cfg)
            self.assertEqual(report.errors, [])
            self.assertEqual(report.exit_code, 0)


if __name__ == "__main__":
    unittest.main()
