# Provenance, Semantic Fidelity & Sanitization

The installable Chinese and English editions follow the production prompts and are distinct from the prompts and comparison overlays used in historical experiments. The original host, test date and evaluation boundary are recorded with each study.

## v0.4.0 provenance & boundaries (2026-12-06)

| Public artifact | Owning evidence, portability changes & explicit exclusions |
| --- | --- |
| `instructions/antigravity{,.zh-CN}/decision-boundaries.md` & `agents/antigravity{,.zh-CN}/*` | Updated with Problem Framing & Premise Verification, Default Problem-Solving Strategy (Research & Reuse First, Custom Implementation Last), and explicit `Verification ≠ Validation` delivery boundaries grounded in Study 08. |
| `tools/security_gate.py` & `tools/test_security_gate.py` | Zero-dependency offline Layer 1 static pre-filter (indirect prompt injection, hidden HTML comments, zero-width smuggling, Bidi Trojan-Source across `.py/.js/.ts/.jsx/.tsx/.mjs/.cjs` with exact line numbers, `package.json`/`setup.py`/`pyproject.toml` install-hook warnings, `os.walk` pruning, 2 MB file cap). Explicitly bounded as Layer 1 pre-filter only (not an OS/container sandbox). |
| `tools/web_runtime_probe.py` & `tools/test_web_runtime_probe.py` | Cross-platform thin Playwright probe with workspace source-tree SHA-256 staleness verification (`--verify-fresh`) and configurable `--channel` (defaults to `msedge` on Windows, bundled Chromium elsewhere; offline hash tests run without Playwright). Explicitly bounded as L2 runtime probe only (does not establish business Validation). |
| `evals/engineering-review/{cases.json,test_run_eval.py}` | Hardened strict blocking assertions after cross-host 4-case evaluation on Claude Code and Codex CLI: keeps strict contract unweakened, excludes non-conclusion `"校验/断言/单测/测试不通过"` false matches, adds `EVAL-02` strict approve prohibition, and adds adversarial unit tests. |
| `research/08-cognitive-calibration-and-evidence-based-pruning.md` & `research/07-...md` | Documents the 5-layer long-horizon failure coupling model, 4-script evidence-based pruning case study (`anti_slop_gate.py` -> official `ruff`; `run_ledger.py` -> native `Git + pytest`), 4 falsified anti-patterns, `n=1` smoke probes, and cross-host 4-case eval results—with all private workspace paths, private project names, and raw session transcripts excluded. |
| **Explicitly excluded private base infrastructure** | Private host sync/maintenance scripts (`sync.py`, `maintain.py`, `check_baseline.py`), private `SessionStart` hooks (`context_hook_v2.py`), personal research CLI packages, local `evals/**/runs/` traces, and private experiment artifacts remain outside this public repository. |

---

## v0.3.0 provenance & boundaries

| Public artifact | Owning evidence and boundary |
| --- | --- |
| `skills/engineering-review/` & `evals/engineering-review/` | Promoted as the canonical upstream SSOT for the read-only engineering review skill (Simplified Chinese canonical edition matching the Chinese rubric/mutant regex anchors in `run_eval.py`). Local `runs/` logs are excluded via `.gitignore`. |
| `adapters/codex/review_receipts.py` | Standalone Codex CLI `0.172.0` JSONL `collab_tool_call` receipt verifier with self-contained synthetic unit tests (`test_review_receipts.py`). |
| `research/07-long-horizon-reliability-and-convergence.md` | Synthesizes 6 open-source repo audits + 1 formal paper, a paused `n=1` 4-arm convergence pilot (bounds explicitly disclosed), and calibrated reliability judgments with all private project names stripped. |
| `docs/continuous-maintenance.md`, `docs/context-engineering.md`, `docs/upstream-skills.md` | Operational engineering practices and upstream third-party links (zero third-party skill code or copyrighted assets bundled). |

---

## v0.2.0 provenance

| Public artifact | Owning evidence and boundary |
| --- | --- |
| Chinese roles in `agents/antigravity.zh-CN/` | Final production `web-researcher` and `independent-reviewer`, with the same frontmatter and rule text. The English edition translates that behavior into the existing install format. |
| `research/data/2026-12-05/` | The three dated study records and closeout. A field allowlist preserves run IDs, counters, timings and scores, excluding conversation IDs, arbitrary tool calls and raw streams. The independent score revisions and known trial contamination have explicit evidence notes. |
| Synthetic fixtures and generator | Author-generated benchmark inputs and the bounded standard-library D5-A output and tests. No renderer bundles, commercial fonts, third-party datasets or public-provider assets are redistributed. |
| On-demand methods and historical rendering case | Adapted from the retained production references and closeout. The case is an artifact-derived synopsis. Private source, assets, identifiers, logs and exact environment configuration are outside this release. External originals are cited by link and keep their own licenses. |

The experiment measured the earlier Chinese baseline and candidate overlays. The six-run reviewer controlled comparison evaluated prompt bodies in isolated single-session review workspaces. The final conditional clause differs in wording from the tested injection. It has an explicit scope gate and is packaged as the production role, without claiming that the experiment measured the final prompt word for word or verified the live dispatch path. The v0.1 smoke record below remains historical. See the [v0.2 data and reproduction guide](../research/data/2026-12-05/README.md) for current verification scope.

### v0.2 package checks

- English and Chinese files were installed into separate disposable profiles. Both passed `audit_config.py` (0 errors, 0 warnings), and `agy mcp list` showed Exa enabled from each copied configuration. All seven existing auditor unit tests passed. Both Chinese role bodies matched the production text, and English role frontmatter and behavior were reviewed against the Chinese editions.
- Recalculation checked all 50 run IDs and the score totals, and the original D5-A standard-library tests passed (8/8). The regenerated F3 audio and F4 signal matched the original SHA-256 values. The D2 and D3 input fixture shapes were checked separately.
- The isolated live dispatch probe timed out. Loading the example MCP configuration and reviewing the prompt files do not establish live invocation or prove behavioral parity across languages. The historical v0.1 live tests remain below.

## v0.1 historical verification

The sections below preserve the original v0.1.0 lineage, isolated smoke probes, and sanitization audit for historical traceability.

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
- [x] **Git history & author identity**: Configured repository-local GitHub noreply author identity (`ttttsdaf <213750692+ttttsdaf@users.noreply.github.com>`) without exposing private email addresses, and verified all Git commits and objects remain clean across v0.1.0, v0.2.0, v0.3.0, v0.3.1, and v0.4.0.
- [x] **Third-party copyrighted content**: No third-party HTML snapshots, copied benchmark suites, or external repo source code bundled; cited external projects remain under their original licenses.

---

## 5. Why Cross-Host Configs Are Deferred

While Exa MCP itself is transport-compatible with other MCP clients, Antigravity-specific mechanisms tested in our studies—such as `trigger: always_on` frontmatter loading, `eager: true` tool schema injection, the `~4KB` tool-output truncation ceiling, `<user_rules>` inheritance into subagents, and `PreInvocation`/`PostToolUse` hook behaviors—do not map 1:1 to Claude Code or Codex CLI. Support for other hosts is deferred until controlled verification runs are performed there.
