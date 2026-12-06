# Antigravity Reference Adapter: Architecture & Setup Guide

> **Scope**: This guide covers the **Antigravity-specific reference adapter** (`instructions/`, `agents/`, `configs/`, `scripts/audit_config.py`). For the host-agnostic portable core (`skills/`, `evals/`, `tools/`, `docs/`) and empirical studies, return to the [repository README](../README.md) ([中文 README](../README.zh-CN.md)).

This adapter binds the repository's evidence-graded reliability boundaries to Antigravity's specific rule loader (`trigger: always_on`), `~4KB` tool-output spillover ceiling, eager MCP schema loading, and read-only subagent sandbox.

Two installable editions are provided:
- **English release edition (default)**: `instructions/antigravity/` and `agents/antigravity/`
- **Simplified Chinese empirically tested reference edition**: `instructions/antigravity.zh-CN/` and `agents/antigravity.zh-CN/` (matching the empirically tested wording from the Dec 1–6 studies, with private local fallback references decoupled)

---

## Reference Adapter Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/architecture-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../assets/architecture-en-light.svg">
  <img alt="Antigravity reference adapter architecture showing always-on rules, retrieval routing, on-demand subagents, and local auditor" src="../assets/architecture-en-light.svg">
</picture>

How the four layers work together on Antigravity:

1. **Always-On Core (3 pruned rules in `instructions/`)**:
   - `decision-boundaries.md` (`P0–P4`): Pairs *premise verification* and *research/reuse-first* triage (compare 2–3 mature tools before custom infrastructure when no constraint forbids dependencies) with strict respect for explicit from-scratch / stdlib-only requests (`0` searches, `0` pushback) and routine closed tasks, plus a 2-failure diagnostic pivot and 3-tier dependency lifecycle (`ephemeral` -> `project` -> `shared`).
   - `web-retrieval.md`: Complementary retrieval routing that avoids concurrent duplicate search calls—uses eager `Exa` (`numResults: 3`, `maxCharacters: 3000`, below Antigravity's `~4KB` file-spillover threshold) for direct official URLs, built-in `search_web` for quick no-URL overviews, dedicated doc MCPs (e.g., `gemini-api-docs`) for their own ecosystems, lazy `github` MCP strictly for specific Issues/PRs/files, and single-switch fallback on rate limits or timeouts.
   - `subagent-delegation.md`: Delegation restraint ("do not delegate for its own sake"), `flash`/`inherit` model tiering, Swarm boundary, and parent-agent final verification.
   - Kept compact (Study 02 historical baseline pruning cut `-20.9%` estimated rule tokens vs. the pre-pruned local rule set; see [Study 02 §6](../research/02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs)).
2. **On-Demand Read-Only Subagents (`agents/`, `0` idle token cost)**:
   - `web-researcher.md` (`flash` sandbox): Fills Antigravity's built-in `research` agent's no-network gap; queries from goals, I/O shapes, and hard constraints to compare asset reuse, production toolchains/standards, and custom code neutrally.
   - `independent-reviewer.md` (`inherit` sandbox): Enters with a clean context to check `file:line` primary evidence, flag flawed premises / unwired contracts, and separate **Verification** from **Validation**.
3. **Read-Only Local Config Auditor (`scripts/audit_config.py`)**:
   - Catches UTF-8 JSON BOM parser crashes, missing `trigger: always_on` frontmatter, Context Rot (`>6,500` rule tokens), and non-eager Exa tool configs before restarting Antigravity.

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

## 8. Upgrading from Earlier Releases (`v0.2` -> `v0.4.0`)

Both editions keep the same install paths (`instructions/antigravity{,.zh-CN}/` and `agents/antigravity{,.zh-CN}/`). When upgrading from `v0.1`/`v0.2` to `v0.4.0`, copy all three rule files and both subagent files from your chosen edition and re-run `python scripts/audit_config.py`.

Key behavioral updates through `v0.4.0` (see [`CHANGELOG.md`](../CHANGELOG.md) for full details):
- **`decision-boundaries.md` (`v0.4.0`)**: Adds problem framing & premise verification before editing (treating *"already fixed / no change needed"* as a valid outcome), VoI/reversibility gating, and the default *Research & Reuse First* strategy.
- **`web-researcher` (`v0.2` -> `v0.4.0`)**: Pass the outcome, I/O shapes, hard constraints, and validation target for unfamiliar or costly choices; checks mature asset reuse, toolchains/standards, and custom implementation neutrally and surfaces counterexamples or contradicted premises.
- **`independent-reviewer` (`v0.2` -> `v0.4.0`)**: Provide the requirement, evidence brief, design, and delivered artifact; checks for flawed-premise execution, downgraded routes, unwired contracts, and `Verification ≠ Validation` gaps.

The original live smoke tests describe the v0.1 configuration. Run fresh checks after upgrading when role behavior matters. [On-demand workflow](research-methods.md) · [Source and verification status](provenance-and-sanitization.md)
