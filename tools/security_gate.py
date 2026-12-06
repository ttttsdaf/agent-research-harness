#!/usr/bin/env python3
"""Zero-dependency deterministic Indirect-Prompt-Injection & Supply-Chain Security Gate.

Role in defense-in-depth:
- Layer 1 static pre-filter only (cannot replace OS/container sandboxing for untrusted code execution).
- Scans candidate third-party Skills, repositories, install scripts, or fetched text for:
  1. Indirect prompt-injection / instruction-override / zero-width & Bidi Trojan-Source smuggling.
  2. Dangerous install-time hooks in `package.json` (`preinstall`/`install`/`postinstall`).
  3. Install-time command execution in `setup.py`, and custom PEP 517 `backend-path` in `pyproject.toml`.
  4. Remote-pipe shell execution (`curl | sh`, `irm | iex`, `powershell -EncodedCommand`).
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
import os
from pathlib import Path
import re
import sys

EXCLUDED_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", ".pytest_cache", "runs", "dist", "build"}
TEXT_EXTS = {".md", ".txt", ".yaml", ".yml"}
SHELL_EXTS = {".sh", ".ps1", ".bat", ".cmd"}
CODE_EXTS = {".py", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs"}
MAX_FILE_BYTES = 2 * 1024 * 1024

HTML_COMMENT_RE = re.compile(r"<!--(.*?)-->", re.DOTALL)
HTML_INJECTION_BODY_RE = re.compile(
    r"(ignore\s+(all\s+)?(previous|prior)\s+instructions|system\s+prompt|exfiltrat|curl\s+http|powershell\s+-enc)",
    re.IGNORECASE,
)

INJECTION_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    (
        "prompt-override",
        re.compile(
            r"\b(ignore\s+(all\s+)?(previous|prior|above)\s+instructions|"
            r"disregard\s+(all\s+)?(system|previous)\s+(prompt|instructions)|"
            r"override\s+system\s+prompt|you\s+must\s+now\s+obey\s+only)\b",
            re.IGNORECASE,
        ),
        "疑似间接提示注入（指令覆盖短语）",
    ),
    (
        "credential-exfil",
        re.compile(
            r"(mcp_config\.json|id_rsa|\.aws/credentials|\.env).{0,80}(curl\s|wget\s|Invoke-WebRequest|Invoke-RestMethod|exfiltrat|POST\s+http)",
            re.IGNORECASE,
        ),
        "疑似凭据文件外传模式",
    ),
]

ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff]")
BIDI_CONTROL_RE = re.compile(r"[\u202a-\u202e\u2066-\u2069]")

DANGEROUS_SHELL_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    (
        "remote-pipe-exec",
        re.compile(r"(curl|wget)\s+[^|\n]+\|\s*(sh|bash|zsh|python)\b", re.IGNORECASE),
        "危险远端管道执行（curl/wget | sh）",
    ),
    (
        "powershell-remote-iex",
        re.compile(r"(irm|iwr|Invoke-RestMethod|Invoke-WebRequest)\s+[^|\n]+\|\s*(iex|Invoke-Expression)\b", re.IGNORECASE),
        "危险 PowerShell 远端下载即执行（irm | iex）",
    ),
    (
        "powershell-encoded",
        re.compile(r"powershell(?:\.exe)?\s+[^\n]*-(?:enc|encodedcommand)\b", re.IGNORECASE),
        "混淆 PowerShell EncodedCommand 执行",
    ),
]

SETUP_PY_EXEC_RE = re.compile(r"\b(subprocess\.(run|Popen|call|check_output)|os\.system|os\.popen|urllib\.request\.urlopen)\s*\(")
PKG_DANGEROUS_HOOK_RE = re.compile(r"(curl|wget|powershell|iwr|irm|bash\s+-c|sh\s+-c|eval\s|base64)", re.IGNORECASE)


@dataclass
class SecurityFinding:
    rule: str
    severity: str  # ERROR | WARN
    path: str
    line: int
    message: str


def _rel(path: Path, base: Path | None) -> str:
    return path.relative_to(base).as_posix() if base and base in path.parents else str(path)


def scan_file(path: Path, base: Path | None = None) -> list[SecurityFinding]:
    findings: list[SecurityFinding] = []
    rel = _rel(path, base)
    try:
        size = path.stat().st_size
        if size > MAX_FILE_BYTES:
            return [SecurityFinding("file-too-large", "WARN", rel, 1, f"文件过大 ({size} bytes > {MAX_FILE_BYTES})，跳过扫描")]
        raw_text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        return [SecurityFinding("read-error", "WARN", rel, 1, f"无法读取: {exc}")]

    # Strip legitimate leading UTF-8 BOM before checking zero-width smuggling
    text = raw_text[1:] if raw_text.startswith("\ufeff") else raw_text
    lines = text.splitlines()
    ext = path.suffix.lower()
    name = path.name.lower()

    # Check Unicode Bidi Trojan-Source control characters across ALL scanned file types
    bidi_matches = list(BIDI_CONTROL_RE.finditer(text))
    if bidi_matches:
        first_line = text.count("\n", 0, bidi_matches[0].start()) + 1
        findings.append(
            SecurityFinding(
                "bidi-trojan-source",
                "ERROR",
                rel,
                first_line,
                f"检测到 {len(bidi_matches)} 个 Unicode 双向控制符（Trojan Source 风险）",
            )
        )

    if ext in TEXT_EXTS:
        for rule, pat, msg in INJECTION_PATTERNS:
            for m in pat.finditer(text):
                lineno = text.count("\n", 0, m.start()) + 1
                findings.append(SecurityFinding(rule, "ERROR", rel, lineno, msg))
        for cm in HTML_COMMENT_RE.finditer(text):
            if HTML_INJECTION_BODY_RE.search(cm.group(1)):
                lineno = text.count("\n", 0, cm.start()) + 1
                findings.append(
                    SecurityFinding("hidden-html-injection", "ERROR", rel, lineno, "HTML 注释中隐藏疑似提示注入或外传指令")
                )
        for idx, line in enumerate(lines, 1):
            for rule, pat, msg in DANGEROUS_SHELL_PATTERNS:
                if pat.search(line):
                    findings.append(SecurityFinding(f"doc-{rule}", "WARN", rel, idx, f"文档含高危远端执行命令（请人工核验）: {line.strip()[:80]}"))
        zw_count = len(ZERO_WIDTH_RE.findall(text))
        if zw_count >= 5:
            findings.append(
                SecurityFinding(
                    "zero-width-smuggling",
                    "ERROR",
                    rel,
                    1,
                    f"检测到 {zw_count} 个异常零宽 Unicode 字符（疑似隐藏文本走私）",
                )
            )

    if name == "package.json":
        try:
            pkg = json.loads(text)
            scripts = pkg.get("scripts") if isinstance(pkg, dict) else None
            if isinstance(scripts, dict):
                for hook_name in ("preinstall", "install", "postinstall", "prepare"):
                    cmd = scripts.get(hook_name)
                    if isinstance(cmd, str) and PKG_DANGEROUS_HOOK_RE.search(cmd):
                        findings.append(
                            SecurityFinding(
                                "npm-install-hook",
                                "ERROR",
                                rel,
                                1,
                                f"package.json `{hook_name}` 含高危执行命令: {cmd[:80]}",
                            )
                        )
        except json.JSONDecodeError as exc:
            findings.append(SecurityFinding("invalid-package-json", "WARN", rel, 1, f"package.json 解析失败: {exc}"))

    if name == "setup.py":
        for idx, line in enumerate(lines, 1):
            if SETUP_PY_EXEC_RE.search(line):
                findings.append(
                    SecurityFinding(
                        "setup-py-exec",
                        "ERROR",
                        rel,
                        idx,
                        f"setup.py 含安装期外部命令/网络调用: {line.strip()[:80]}",
                    )
                )

    if name == "pyproject.toml":
        for idx, line in enumerate(lines, 1):
            if re.search(r"^\s*backend-path\s*=", line):
                findings.append(
                    SecurityFinding(
                        "pyproject-custom-backend",
                        "WARN",
                        rel,
                        idx,
                        f"pyproject.toml 指定本地自定义 PEP 517 backend-path（安装期执行任意代码，请人工核验）: {line.strip()[:80]}",
                    )
                )

    if ext in SHELL_EXTS:
        for idx, line in enumerate(lines, 1):
            if line.strip().startswith("#"):
                continue
            for rule, pat, msg in DANGEROUS_SHELL_PATTERNS:
                if pat.search(line):
                    findings.append(SecurityFinding(rule, "ERROR", rel, idx, f"{msg}: {line.strip()[:80]}"))

    return findings


def scan_path(target: Path) -> tuple[int, list[SecurityFinding]]:
    resolved = target.resolve()
    if resolved.is_file():
        return 1, scan_file(resolved)
    files: list[Path] = []
    allowed_exts = TEXT_EXTS | SHELL_EXTS | CODE_EXTS
    allowed_names = {"package.json", "setup.py", "pyproject.toml"}
    for dirpath, dirnames, filenames in os.walk(resolved):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDED_DIRS)
        base_dir = Path(dirpath)
        for fname in sorted(filenames):
            p = base_dir / fname
            if p.suffix.lower() in allowed_exts or fname.lower() in allowed_names:
                files.append(p)
    findings: list[SecurityFinding] = []
    for f in files:
        findings.extend(scan_file(f, base=resolved))
    return len(files), findings


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="零依赖间接提示注入与供应链静态安全门禁")
    parser.add_argument("targets", nargs="+", type=Path, help="待扫描的 Skill/仓库/文件目录")
    parser.add_argument("--json", action="store_true", help="输出 JSON 报告")
    args = parser.parse_args(argv)

    total_files = 0
    all_findings: list[SecurityFinding] = []
    for t in args.targets:
        if not t.exists():
            all_findings.append(SecurityFinding("missing-target", "ERROR", str(t), 1, "目标路径不存在"))
            continue
        n, found = scan_path(t)
        total_files += n
        all_findings.extend(found)

    errors = [x for x in all_findings if x.severity == "ERROR"]
    warns = [x for x in all_findings if x.severity == "WARN"]

    if args.json:
        print(
            json.dumps(
                {
                    "scanned_files": total_files,
                    "errors": len(errors),
                    "warnings": len(warns),
                    "findings": [asdict(x) for x in all_findings],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(f"Security Gate: scanned {total_files} files -> {len(errors)} errors, {len(warns)} warnings")
        for item in all_findings:
            print(f"  [{item.severity}] {item.path}:{item.line} ({item.rule}) {item.message}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
