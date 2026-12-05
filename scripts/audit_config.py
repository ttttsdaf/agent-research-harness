#!/usr/bin/env python3
"""Read-only Antigravity configuration health and token-budget auditor.

Uses only the Python standard library (Python 3.10+). Never prints credentials,
headers, or secret values from MCP or host configuration files.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

SUPPORTED_HOOK_EVENTS = {
    "SessionStart",
    "PreToolUse",
    "PostToolUse",
    "PreInvocation",
    "PostInvocation",
    "Stop",
}
MAX_RULE_BYTES = 24_000
DEFAULT_WARN_TOKENS = 6_500
DEFAULT_MAX_TOKENS = 20_000


@dataclass
class AuditReport:
    """Structured result of an Antigravity configuration audit."""

    infos: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    always_on_tokens: int = 0

    @property
    def exit_code(self) -> int:
        return 1 if self.errors else 0


def estimate_tokens(text: str) -> int:
    """Estimate mixed CJK/ASCII token count conservatively."""
    cjk = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    other = len(text) - cjk
    return int(cjk * 1.15 + other * 0.30)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Parse flat key-value YAML frontmatter if present at the top of a file."""
    cleaned = text.lstrip("\ufeff")
    if not cleaned.startswith("---"):
        return None
    match = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", cleaned, re.S)
    if not match:
        return None
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta


def read_json_object(path: Path, label: str, report: AuditReport) -> dict[str, Any] | None:
    """Read a JSON file (rejecting UTF-8 BOM, which breaks Antigravity) and ensure root is a dict."""
    try:
        raw_bytes = path.read_bytes()
    except OSError as exc:
        report.errors.append(f"Failed to read {label}: {exc}")
        return None
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        report.errors.append(
            f"UTF-8 BOM detected in {label} (breaks Antigravity JSON parser); re-save as UTF-8 without BOM."
        )
        return None
    try:
        data = json.loads(raw_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        report.errors.append(f"Invalid JSON in {label}: {exc}")
        return None
    if not isinstance(data, dict):
        report.errors.append(f"Expected JSON object in {label}, got {type(data).__name__}")
        return None
    return data


def resolve_path(raw: str, base_dir: Path) -> Path:
    """Resolve ~/ or relative paths cleanly against a base directory."""
    if raw.startswith(("~/", "~\\")):
        return Path.home() / raw[2:]
    if raw.startswith("/") or re.match(r"^[a-zA-Z]:[\\/]", raw):
        return Path(raw)
    return base_dir / raw


def discover_enabled_plugins(
    config_root: Path, cfg: dict[str, Any], report: AuditReport
) -> list[Path]:
    """Return enabled plugin directories under <config_root>/plugins."""
    plugins_dir = config_root / "plugins"
    if not plugins_dir.exists():
        return []
    raw_states = cfg.get("plugins")
    plugin_states: dict[str, Any] = raw_states if isinstance(raw_states, dict) else {}
    enabled: list[Path] = []
    for pdir in sorted(plugins_dir.iterdir()):
        if not pdir.is_dir() or not (pdir / "plugin.json").exists():
            continue
        pmeta = read_json_object(pdir / "plugin.json", f"plugin:{pdir.name}/plugin.json", report)
        if pmeta is None or pmeta.get("disabled") is True:
            continue
        state = plugin_states.get(pdir.name)
        if isinstance(state, dict) and state.get("enabled") is False:
            continue
        enabled.append(pdir)
    return enabled


def audit_rules(
    config_root: Path,
    workspace_root: Path | None,
    enabled_plugins: list[Path],
    warn_tokens: int,
    max_tokens: int,
    report: AuditReport,
) -> None:
    """Validate rule frontmatter, byte caps, and always-on token budget."""
    rule_files: list[tuple[str, Path]] = []
    global_rules_dir = config_root / "rules"
    if global_rules_dir.exists():
        for rf in sorted(global_rules_dir.glob("*.md")):
            rule_files.append(("global", rf))
    for pdir in enabled_plugins:
        prules = pdir / "rules"
        if prules.exists():
            for rf in sorted(prules.glob("*.md")):
                rule_files.append((f"plugin:{pdir.name}", rf))

    global_tokens = 0
    for scope, rf in rule_files:
        try:
            text = rf.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError) as exc:
            report.errors.append(f"Failed to read rule {rf.name}: {exc}")
            continue
        size = rf.stat().st_size
        tok = estimate_tokens(text)
        if size > MAX_RULE_BYTES:
            report.errors.append(f"Rule exceeds {MAX_RULE_BYTES}B limit ({size}B): {rf.name}")
        if rf.name not in {"AGENTS.md", "GEMINI.md"}:
            fm = parse_frontmatter(text)
            if not fm or "trigger" not in fm:
                report.errors.append(
                    f"Rule missing YAML frontmatter or 'trigger:' (silent skip risk): {rf.name}"
                )
                continue
            if fm.get("trigger") == "always_on":
                global_tokens += tok
        else:
            global_tokens += tok
        report.infos.append(f"Rule [{scope}] {rf.name}: {size}B (~{tok} tokens)")

    ws_tokens = 0
    if workspace_root is not None:
        ws_agents = workspace_root / "AGENTS.md"
        if ws_agents.exists():
            try:
                ws_text = ws_agents.read_text(encoding="utf-8-sig")
            except (OSError, UnicodeDecodeError) as exc:
                report.errors.append(f"Failed to read workspace AGENTS.md: {exc}")
            else:
                ws_tokens = estimate_tokens(ws_text)
                report.infos.append(
                    f"Rule [workspace] AGENTS.md: {ws_agents.stat().st_size}B (~{ws_tokens} tokens)"
                )

    total_tokens = global_tokens + ws_tokens
    report.always_on_tokens = total_tokens
    report.infos.append(
        f"Rules budget: global ~{global_tokens} tokens, total ~{total_tokens} / {max_tokens} tokens"
    )
    if total_tokens > max_tokens:
        report.errors.append(
            f"Total always-on rules estimate (~{total_tokens} tokens) exceeds {max_tokens}."
        )
    elif total_tokens > warn_tokens:
        report.warnings.append(
            f"Total always-on rules estimate (~{total_tokens} tokens) exceeds {warn_tokens}; watch Context Rot."
        )


def audit_agents(config_root: Path, report: AuditReport) -> None:
    """Validate custom subagent markdown definitions if present."""
    agents_dir = config_root / "agents"
    if not agents_dir.exists():
        return
    for af in sorted(agents_dir.glob("*.md")):
        try:
            text = af.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError) as exc:
            report.errors.append(f"Failed to read agent {af.name}: {exc}")
            continue
        fm = parse_frontmatter(text)
        if not fm or not fm.get("name") or not fm.get("description"):
            report.errors.append(f"Agent missing 'name' or 'description' frontmatter: {af.name}")
        else:
            report.infos.append(f"Agent verified: {fm['name']} ({af.name})")


def audit_mcp_config(config_root: Path, report: AuditReport) -> None:
    """Check mcp_config.json structure and Exa eager settings without exposing secrets."""
    mcp_path = config_root / "mcp_config.json"
    if not mcp_path.exists():
        report.infos.append("mcp_config.json not found (skipped)")
        return
    data = read_json_object(mcp_path, "mcp_config.json", report)
    if data is None:
        return

    servers = data.get("mcpServers")
    if not isinstance(servers, dict):
        report.errors.append("mcp_config.json missing 'mcpServers' object")
        return

    report.infos.append(f"mcp_config.json valid ({len(servers)} configured servers)")
    exa = servers.get("exa")
    if not isinstance(exa, dict):
        report.warnings.append("Exa MCP server ('exa') is not configured in mcp_config.json")
        return

    raw_tools = exa.get("tools")
    tools: dict[str, Any] = raw_tools if isinstance(raw_tools, dict) else {}
    missing_eager = [
        tool_name
        for tool_name in ("web_search_exa", "web_fetch_exa")
        if not (isinstance(tools.get(tool_name), dict) and tools[tool_name].get("eager") is True)
    ]
    if missing_eager:
        report.warnings.append(
            f"Exa tools without 'eager: true' ({', '.join(missing_eager)}) may add schema-discovery turns."
        )
    else:
        report.infos.append("Exa MCP eager configuration verified (web_search_exa, web_fetch_exa)")


def check_hook_command(cmd: str, hook_dir: Path, errors: list[str], label: str) -> None:
    """Verify that a hook's executable and referenced script exist."""
    if not cmd.strip():
        errors.append(f"Empty hook command in {label}")
        return
    try:
        tokens = shlex.split(cmd, posix=(os.name != "nt"))
    except ValueError:
        tokens = cmd.split()
    if not tokens:
        errors.append(f"Unparseable hook command in {label}")
        return

    exe = tokens[0].strip("\"'")
    has_path_sep = "/" in exe or "\\" in exe
    if (
        exe.startswith(("~/", "~\\"))
        or re.match(r"^[a-zA-Z]:[\\/]", exe)
        or has_path_sep
    ):
        exe_path: Path | None = resolve_path(exe, hook_dir)
    else:
        resolved = shutil.which(exe)
        exe_path = Path(resolved) if resolved else None

    if exe_path is None or not exe_path.exists():
        errors.append(f"Hook executable not found ({exe}) in {label}")

    for tok in tokens[1:]:
        cleaned = tok.strip("\"'")
        if cleaned.startswith("-"):
            continue
        if re.search(r"\.(py|ps1|sh|mjs|js|bat|cmd)$", cleaned, re.I):
            sp = resolve_path(cleaned, hook_dir)
            if not sp.exists():
                errors.append(f"Hook script not found ({sp.name}) in {label}")


def audit_hooks(
    config_root: Path,
    workspace_root: Path | None,
    enabled_plugins: list[Path],
    report: AuditReport,
) -> None:
    """Validate active hooks.json files and referenced scripts."""
    hook_files: list[Path] = []
    if (config_root / "hooks.json").exists():
        hook_files.append(config_root / "hooks.json")
    for pdir in enabled_plugins:
        if (pdir / "hooks.json").exists():
            hook_files.append(pdir / "hooks.json")
    if workspace_root is not None and (workspace_root / ".agents" / "hooks.json").exists():
        hook_files.append(workspace_root / ".agents" / "hooks.json")

    for hf in hook_files:
        hdata = read_json_object(hf, hf.name, report)
        if hdata is None:
            continue
        for hname, hspec in hdata.items():
            if not isinstance(hspec, dict) or hspec.get("enabled") is False:
                continue
            for ev, handlers in hspec.items():
                if ev == "enabled":
                    continue
                if ev not in SUPPORTED_HOOK_EVENTS:
                    report.errors.append(f"Unsupported hook event '{ev}' in {hf.name} ({hname})")
                    continue
                if not isinstance(handlers, list):
                    continue
                for entry in handlers:
                    if not isinstance(entry, dict):
                        continue
                    nested = entry.get("hooks")
                    items = nested if isinstance(nested, list) else [entry]
                    for item in items:
                        if isinstance(item, dict) and "command" in item:
                            check_hook_command(str(item["command"]), hf.parent, report.errors, f"{hf.name}:{hname}:{ev}")
            report.infos.append(f"Active hook verified: {hname} ({hf.parent.name})")


def compile_patterns(raw_list: Any, label: str, report: AuditReport) -> list[tuple[str, re.Pattern[str]]]:
    """Compile regex strings safely, recording invalid patterns as errors."""
    if not isinstance(raw_list, list):
        return []
    compiled: list[tuple[str, re.Pattern[str]]] = []
    for raw in raw_list:
        pat_str = str(raw)
        try:
            compiled.append((pat_str, re.compile(pat_str)))
        except re.error as exc:
            report.errors.append(f"Invalid regex '{pat_str}' in {label}: {exc}")
    return compiled


def audit_workspace_skills(workspace_root: Path | None, report: AuditReport) -> None:
    """Validate workspace .agents/skills.json if present."""
    if workspace_root is None:
        return
    sj_path = workspace_root / ".agents" / "skills.json"
    if not sj_path.exists():
        return
    sj = read_json_object(sj_path, "workspace skills.json", report)
    if sj is None:
        return

    entries = sj.get("entries")
    if not isinstance(entries, list):
        report.errors.append("Workspace skills.json missing 'entries' list")
        return

    for entry in entries:
        if not isinstance(entry, dict):
            report.errors.append("Workspace skills.json contains non-object entry")
            continue
        raw_path = str(entry.get("path", "")).strip()
        if not raw_path or raw_path.startswith(("~/", "~\\", "/", "\\")) or re.match(r"^[a-zA-Z]:[\\/]", raw_path):
            report.errors.append(
                f"Workspace skills.json uses empty or non-workspace path '{raw_path}'; use a workspace-relative path."
            )
            continue
        resolved = resolve_path(raw_path, workspace_root)
        if not resolved.is_dir():
            report.errors.append(f"Workspace skills.json entry path missing: {raw_path}")
            continue
        inc = compile_patterns(entry.get("include_only", []), "workspace skills.json include_only", report)
        exc_pats = [pat for _, pat in compile_patterns(entry.get("exclude", []), "workspace skills.json exclude", report)]
        inc_hits: dict[str, list[str]] = {p: [] for p, _ in inc}
        matched: list[str] = []
        for child in sorted(resolved.iterdir()):
            if not child.is_dir() or not (child / "SKILL.md").exists():
                continue
            name = child.name
            if exc_pats and any(p.search(name) for p in exc_pats):
                continue
            if inc:
                hit_any = False
                for raw_pat, pat in inc:
                    if pat.search(name):
                        inc_hits[raw_pat].append(name)
                        hit_any = True
                if not hit_any:
                    continue
            try:
                skill_text = (child / "SKILL.md").read_text(encoding="utf-8-sig")
            except (OSError, UnicodeDecodeError) as exc:
                report.errors.append(f"Failed to read skill {name}/SKILL.md: {exc}")
                continue
            fm = parse_frontmatter(skill_text)
            if not fm or "name" not in fm or "description" not in fm:
                report.errors.append(f"Skill missing valid frontmatter: {name}/SKILL.md")
                continue
            matched.append(name)
        for raw_pat, hits in inc_hits.items():
            if not hits:
                report.errors.append(
                    f"Workspace skills.json include_only pattern '{raw_pat}' matched 0 skills."
                )
        report.infos.append(f"Workspace skills.json ({raw_path}): matched {len(matched)} skills")


def run_audit(
    config_root: Path,
    workspace_root: Path | None = None,
    warn_tokens: int = DEFAULT_WARN_TOKENS,
    max_tokens: int = DEFAULT_MAX_TOKENS,
) -> AuditReport:
    """Execute all configuration health checks against config_root and optional workspace_root."""
    report = AuditReport()
    cfg: dict[str, Any] = {}
    config_path = config_root / "config.json"
    if config_path.exists():
        loaded = read_json_object(config_path, "config.json", report)
        if loaded is not None:
            cfg = loaded
    else:
        report.infos.append("config.json not found (checking rules/agents/mcp directly)")

    enabled_plugins = discover_enabled_plugins(config_root, cfg, report)
    audit_rules(config_root, workspace_root, enabled_plugins, warn_tokens, max_tokens, report)
    audit_agents(config_root, report)
    audit_mcp_config(config_root, report)
    audit_hooks(config_root, workspace_root, enabled_plugins, report)
    audit_workspace_skills(workspace_root, report)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit Antigravity rules, agents, MCP, and hooks.")
    default_cfg = os.environ.get("ANTIGRAVITY_CONFIG_DIR") or str(Path.home() / ".gemini" / "config")
    parser.add_argument("--config-dir", type=Path, default=Path(default_cfg), help="Antigravity config root")
    parser.add_argument("--workspace", type=Path, default=None, help="Optional workspace root")
    parser.add_argument("--warn-tokens", type=int, default=DEFAULT_WARN_TOKENS, help="Token warning threshold")
    parser.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS, help="Token hard limit")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    report = run_audit(
        config_root=args.config_dir.expanduser().resolve(),
        workspace_root=args.workspace.expanduser().resolve() if args.workspace else None,
        warn_tokens=args.warn_tokens,
        max_tokens=args.max_tokens,
    )

    if args.json:
        print(
            json.dumps(
                {
                    "ok": report.exit_code == 0,
                    "always_on_tokens": report.always_on_tokens,
                    "infos": report.infos,
                    "warnings": report.warnings,
                    "errors": report.errors,
                },
                indent=2,
            )
        )
        return report.exit_code

    print("=== Antigravity Config Audit ===")
    for line in report.infos:
        print("  [INFO]", line)
    for line in report.warnings:
        print("  [WARN]", line)
    for line in report.errors:
        print("  [FAIL]", line)
    print(f"Summary: {len(report.errors)} errors, {len(report.warnings)} warnings")
    return report.exit_code


if __name__ == "__main__":
    sys.exit(main())
