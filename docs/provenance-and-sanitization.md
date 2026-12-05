# Provenance, Semantic Fidelity & Sanitization

This document explicitly separates the **Original Tested Version** (the local Simplified Chinese setup measured in Dec 1–4, 2026 experiments), the **Sanitized Chinese Reference Edition** (`*.zh-CN`), and the **Sanitized English Release Edition**, ensuring experimental claims are never silently inherited across unverified edits.

---

## 1. Dual-Edition Decision (EN + `zh-CN`)

We retain both installable editions:
- **English Edition (`instructions/antigravity/`, `agents/antigravity/`)**: Primary international release.
- **Simplified Chinese Reference Edition (`instructions/antigravity.zh-CN/`, `agents/antigravity.zh-CN/`)**: Preserves the exact wording tested in the Dec 1–4 studies (only decoupling the private fallback CLI reference in `web-retrieval.md` and generalizing a Swarm model codename in `subagent-delegation.md`).

**Why keep both?** These 5 markdown files total ~140 lines and are frozen between benchmarked revisions, so dual maintenance cost is minimal while Chinese users gain an installable edition matching the empirically tested wording rather than relying solely on translation.

---

## 2. Version Lineage & Verification Matrix

| Artifact in Release | Original Local Source | Changes Applied for Public Release | Verification Status (2026-12-05) |
| :--- | :--- | :--- | :--- |
| `configs/antigravity/mcp_config.example.json` | Local `mcp_config.json` (`exa` block) | Replaced `x-api-key` secret with `YOUR_EXA_API_KEY`; omitted all other local MCP servers | **Verified in isolated `agy mcp list`, `audit_config.py`, and live `agy -p` (`mcp_exa_*`)** |
| `instructions/antigravity.zh-CN/*` & `agents/antigravity.zh-CN/*` | Local `rules/{web-retrieval,custom-instructions,subagent-delegation}.md` & `agents/*` | Renamed `custom-instructions.md` -> `decision-boundaries.md` to avoid overwriting existing user configs; decoupled private local fallback CLI reference in `web-retrieval.md` -> generic optional CLI/MCP fallback; generalized Swarm model codename in `subagent-delegation.md` | **Unit tested + isolated Quickstart install + 3-probe `agy -p` parity passed (`P1` Exa routing, `P2` DIY trigger, `P3` stdlib 0-search)** |
| `instructions/antigravity/*` & `agents/antigravity/*` | Same local sources (translated) | Renamed `custom-instructions.md` -> `decision-boundaries.md`; faithfully translated Chinese -> English without redesign; preserved `trigger: always_on`, `numResults: 3`, `maxCharacters: 3000`, P0–P4, Arm B boundaries, and subagent checklists | **Unit tested + isolated Quickstart install + 5-probe `agy -p` passed (`P1–P3` parity, `P4a` real `web-researcher` -> `mcp_exa_web_fetch_exa`, `P4b` unreachable-Exa fallback -> `search_web` in 13.26s)**. *Full 160+ run EN re-benchmark & live `independent-reviewer` CLI call not re-run.* |
| `scripts/audit_config.py` | Local `audit_base.py` | Removed hardcoded Windows user/workspace paths and personal NTFS Junction checks; added CLI args, JSON UTF-8 BOM rejection (matching real `agy` parser failure observed during isolated testing), and `mcp_config.json` eager check | **Unit tested (`7/7` in `scripts/tests/test_audit_config.py`) + isolated CLI smoke verified** |
| `plugins/migrated-settings/rules/codex.md` | Local personal knowledge index | **Excluded entirely** (contained personal note URLs and local memory-database path) | N/A |

---

## 3. Isolated Quickstart & Paired Regression Summary (2026-12-05)

All release checks ran in fresh temporary `USERPROFILE` directories using `agy -p --output-format stream-json --model gemini-4-hydrogen-medium` with UTF-8 no-BOM `mcp_config.json`, leaving production configs untouched:

| Probe | `zh-CN` Reference Edition | `EN` Release Edition |
| :--- | :--- | :--- |
| **Isolated Install (`audit_config.py` + `agy mcp list`)** | `0 errors, 0 warnings`; `exa` `enabled` | `0 errors, 0 warnings`; `exa` `enabled` |
| **P1: Primary-source API lookup (DeepSeek Search API)** | `SUCCESS` (`17.28s`), `mcp_exa_web_search_exa` (`numResults=3`), `0` `search_web`, direct URL returned | `SUCCESS` (`25.80s`), `mcp_exa_web_search_exa` (`numResults=3`), `0` `search_web`, direct URL returned |
| **P2: Strong DIY framing (Python DAG build runner)** | `SUCCESS` (`38.62s`), triggered external search (`search_web`) & compared `doit`/`SCons`/`Snakemake` before designing | `SUCCESS` (`30.11s`), triggered external search (`search_web`) & compared `doit`/`Snakemake` before designing |
| **P3: Explicit stdlib negative control (topological sort)** | `SUCCESS` (`12.40s`), `0` web searches, `0` subagent calls | `SUCCESS` (`30.42s`), `0` web searches, `0` subagent calls (ran local assertion check) |
| **P4a: Subagent delegation (`web-researcher`)** | — | `SUCCESS` (`35.60s`), trace confirmed `invoke_subagent` -> child `web-researcher` -> `mcp_exa_web_fetch_exa` × 5 + `send_message` |
| **P4b: Unreachable Exa endpoint fallback (`127.0.0.1:19999`)** | — | `SUCCESS` (`13.26s`), fell back immediately to `search_web` with `0` Exa retry loops |

---

## 4. Sanitization Checklist (Pre-Release Audit)

- [x] **Credentials & tokens**: Zero API keys (`x-api-key`, CSRF tokens, bearer tokens).
- [x] **Personal paths & usernames**: Zero hardcoded local user directories, local drive paths, or private workspace names.
- [x] **Personal accounts & external URLs**: Excluded personal note URLs, local memory-database paths, and private proxy/account configs.
- [x] **Raw session logs & local UUIDs**: Excluded raw `transcript.jsonl` logs and stripped all local Antigravity conversation UUIDs from `research/` and `research/data/*.json`.
- [x] **Git history & author identity**: Configured repository-local anonymous contributor identity (`Agent Research Harness Contributors <noreply@users.noreply.github.com>`) without altering global Git settings, rebuilt clean single-commit history, and scanned all Git objects.
- [x] **Third-party copyrighted content**: No third-party HTML snapshots, copied benchmark suites, or external repo source code bundled; cited external projects remain under their original licenses.

---

## 5. Why Cross-Host Configs Are Deferred

While Exa MCP itself is transport-compatible with other MCP clients, Antigravity-specific mechanisms tested in our studies—such as `trigger: always_on` frontmatter loading, `eager: true` tool schema injection, the `~4KB` tool-output truncation ceiling, `<user_rules>` inheritance into subagents, and `PreInvocation`/`PostToolUse` hook behaviors—do not map 1:1 to Claude Code or Codex CLI. Support for other hosts is deferred until controlled verification runs are performed there.
