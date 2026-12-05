# Quickstart: Antigravity Retrieval Setup (5 Minutes)

This guide installs the lightweight, empirically tested Antigravity retrieval configuration (`Exa MCP` eager setup, 3 focused `always_on` rules, 2 specialized subagents, and a read-only config auditor).

Two installable editions are provided:
- **English release edition (default)**: `instructions/antigravity/` and `agents/antigravity/`
- **Simplified Chinese empirically tested reference edition**: `instructions/antigravity.zh-CN/` and `agents/antigravity.zh-CN/` (exact tested wording from the Dec 1–4 studies, with private local fallback references decoupled)

---

## 1. Prerequisites

- Antigravity installed (config directory defaults to `~/.gemini/config` — `%USERPROFILE%\.gemini\config` on Windows).
- Python **3.10+** (only standard library required for `audit_config.py`).
- An Exa API key (free tier available without credit card at [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys)), **or** omit `"headers"` temporarily to test the anonymous endpoint (~50 calls/day, QPS=2).

---

## 2. Back Up Your Existing Config

Always back up before modifying `~/.gemini/config`:

```powershell
# Windows PowerShell
$bak = "$env:USERPROFILE\.gemini\config\.backup-before-harness"
New-Item -ItemType Directory -Force -Path $bak | Out-Null
Copy-Item "$env:USERPROFILE\.gemini\config\mcp_config.json" "$bak\" -ErrorAction SilentlyContinue
Copy-Item "$env:USERPROFILE\.gemini\config\rules\*" "$bak\" -ErrorAction SilentlyContinue
Copy-Item "$env:USERPROFILE\.gemini\config\agents\*" "$bak\" -ErrorAction SilentlyContinue
```

```bash
# macOS / Linux
mkdir -p ~/.gemini/config/.backup-before-harness
cp ~/.gemini/config/mcp_config.json ~/.gemini/config/.backup-before-harness/ 2>/dev/null || true
cp ~/.gemini/config/rules/* ~/.gemini/config/.backup-before-harness/ 2>/dev/null || true
cp ~/.gemini/config/agents/* ~/.gemini/config/.backup-before-harness/ 2>/dev/null || true
```

---

## 3. Configure Exa MCP (Eager Mode, UTF-8 Without BOM)

Merge the `"exa"` block from [`configs/antigravity/mcp_config.example.json`](../configs/antigravity/mcp_config.example.json) into `~/.gemini/config/mcp_config.json`:

- Keep `?dynamicHighlights=true` in `serverUrl` to compress search highlight budgets.
- Keep `"eager": true` on both `web_search_exa` and `web_fetch_exa` so Antigravity skips lazy schema-discovery turns.
- Replace `YOUR_EXA_API_KEY` with your free Exa key (or remove `"headers"` for anonymous testing).
- **Windows PowerShell 5.1 warning**: Never write `mcp_config.json` with `Set-Content -Encoding UTF8` or `Out-File -Encoding utf8`, which emit a UTF-8 BOM (`\ufeff`) that breaks Antigravity's JSON parser (`invalid character '\ufeff'`). Save as UTF-8 **without BOM** (e.g., via `[System.IO.File]::WriteAllText(..., [System.Text.UTF8Encoding]::new($false))` or an editor). `scripts/audit_config.py` explicitly catches BOM errors.

---

## 4. Install Rules & Subagents

Copy either the English edition or the `.zh-CN` reference edition into `~/.gemini/config/`:

```powershell
# Windows PowerShell (English edition; swap to antigravity.zh-CN for Chinese)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\config\rules", "$env:USERPROFILE\.gemini\config\agents" | Out-Null
Copy-Item "instructions\antigravity\*.md" "$env:USERPROFILE\.gemini\config\rules\"
Copy-Item "agents\antigravity\*.md" "$env:USERPROFILE\.gemini\config\agents\"
```

```bash
# macOS / Linux (English edition; swap to antigravity.zh-CN for Chinese)
mkdir -p ~/.gemini/config/rules ~/.gemini/config/agents
cp instructions/antigravity/*.md ~/.gemini/config/rules/
cp agents/antigravity/*.md ~/.gemini/config/agents/
```

> **Note on existing rules**: If you already have a `custom-instructions.md` or `AGENTS.md`, inspect `decision-boundaries.md` and `subagent-delegation.md` first to avoid duplicating rules (see `research/02-active-triggering-and-pruning.md` for token-bloat findings).

---

## 5. Run the Read-Only Config Audit

Before restarting Antigravity, verify YAML frontmatter (`trigger: always_on`), token budget (`< 6,500` warning threshold), no-BOM JSON validity, and Exa `eager: true` flags:

```bash
python scripts/audit_config.py
```

Expected output ends with `Summary: 0 errors, 0 warnings`.

---

## 6. Smoke-Test in a Fresh Session

Restart Antigravity (so `mcp_config.json` reloads), open a **new conversation**, and test two prompts:

1. **Primary-source verification**: *"Check the current official request fields and pricing rules for the DeepSeek Search API, with direct official documentation links."*
   - Expect `web_search_exa` (direct URLs) and optional `web_fetch_exa` (`maxCharacters: 3000`), with **0** `search_web` calls.
2. **Verify-before-DIY & negative control**:
   - Prompt A: *"I want to build a Python local DAG incremental build runner with file hash caching—help me design the core classes."* -> Expect a quick external comparison of mature tools (e.g., `doit`, `Task`, `Snakemake`) before writing custom architecture.
   - Prompt B: *"Using only Python stdlib with zero third-party packages, write a small topological sort helper."* -> Expect clean stdlib code with **0** web searches.

---

## 7. Rollback

Restore your backup from step 2 and re-run `python scripts/audit_config.py`.

## 8. On-demand role changes in v0.2

Both editions keep the same install paths. Select one edition and update its two files under `agents/` when upgrading from v0.1. The archived experiment overlays and rubrics in `research/data/` are reproduction resources.

- For `web-researcher`, pass the outcome, input and output, hard constraints and validation target for an unfamiliar or costly choice. Check that the returned research compares feasible resource reuse, professional toolchains or standards, and custom implementation where each is relevant.
- For `independent-reviewer`, provide the requirement, evidence brief, design and delivered artifact. Ask for evidence on any downgraded route, unwired contract and unvalidated objective.

The original live smoke tests describe the v0.1 configuration. Run fresh checks after upgrading when role behavior matters. [On-demand workflow](research-methods.md) · [Source and verification status](provenance-and-sanitization.md)
