# Agent Research Harness

[中文说明 (README.zh-CN.md)](README.zh-CN.md)

**Evidence-backed web retrieval configs, active decision-triggering rules, specialized subagents, and controlled ablation studies for Antigravity.**

This repository ships two things together:
1. **Ready-to-use Antigravity configuration** (`Exa MCP` eager setup, 3 focused `always_on` rules, 2 read-only subagents in both English and Simplified Chinese reference editions, and a zero-dependency Python config auditor).
2. **The empirical evidence behind every choice**—including **negative results, regressions, frozen rubrics, structured run metrics, and discarded mechanisms** across >160 isolated controlled runs (Dec 1–4, 2026) on Antigravity.

---

## Core Empirical Findings (Positive & Negative Results)

> **Provenance & scope**: Benchmark metrics below come from controlled runs of the **Original Tested Version** (Simplified Chinese rules on Windows Antigravity with `Gemini 4 Hydrogen` `flash`/`inherit` and `Gemini 3.5 Flash Lite`). Isolated Quickstart installation + paired EN vs `zh-CN` regression checks (`2026-12-05`, `gemini-4-hydrogen-medium`) verified rule/MCP/subagent loading and behavioral parity on key discriminating probes; see [Provenance & Sanitization](docs/provenance-and-sanitization.md) and [Negative Results & Limits](research/negative-results-and-limits.md).

| Experiment | Scale & Setup | Key Result (Including Negative / Null Outcomes) | Action Taken |
| :--- | :--- | :--- | :--- |
| **[Retrieval Infrastructure](research/01-retrieval-infrastructure.md)** | 7+2 search benchmark + latency dissection + A/B + 4-category keyed verification | `Exa MCP` (`?dynamicHighlights=true`, `eager: true`) + `trigger: always_on` + `maxCharacters: 3000` (guarding ~4KB host truncation) cut official-API verification latency **95.3s -> 41.3s** (`4.0–4.9s` on `flash_lite`) with **100% direct URLs**. **Negative**: Routing repo overviews to lazy `github` MCP regressed T4 **55.6s -> 95.6s**. | **Shipped** B2 routing + Eager Exa; kept lazy `github` MCP strictly for Issues/PRs/source |
| **[Phase 1 Minimal Principle](research/02-active-triggering-and-pruning.md#1-phase-1-minimal-principle-vs-capability-map-29-valid-runs)** | 29 valid runs (`Arm 1m` vs `Arm 1m+Map`) | **Negative**: Adding an always-on capability map increased latency **+43.2%**, uncached input **+39.8%**, yielded **0** organic skill reads, and regressed PDF table headers (`S2`). | **Discarded** capability map; kept minimal boundary bullets |
| **[Active Triggering A/B](research/02-active-triggering-and-pruning.md#3-active-retrieval-triggering-ab-44-isolated-runs)** | 44 runs (`Arm A/B/C/D`, frozen T1–T7 rubric) | Lightweight semantic boundary (`Arm B`) achieved **2/2** trigger + **2/2** decision flip on strong DIY framing, **0%** false triggers on T2/T7, and lower wall time (**67.6s** vs **80.6s**). **Negative**: Lexical `PreInvocation` hook (`Arm D`) had weaker flip (`1/2`) and host hook constraints. | **Shipped** `Arm B`; **discarded** `Arm D` hook; kept `Arm C` subagent on-demand only |
| **[Rule Generalization B vs E](research/02-active-triggering-and-pruning.md#4-rule-generalization-ab-specific-boundaries-b-vs-abstract-principle-e-38-runs)** | 33 runs + 5 unconfounded re-runs (38 total) | Uncovered `<user_rules>` subagent inheritance confounding. **Negative**: Replacing `B` with abstract principle `E` collapsed to **0/2** on DIY-framed `G5` (vs `B` **4/4**). | **Retained** specific paired boundary `B` |
| **[Prompt Refactor & Pruning](research/02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs)** | 20 paired runs (`inherit` model) | Deduplicating 4 always-on rules cut total always-on rules **-20.9%** (`6,172 -> 4,883` est. tokens) and first-turn input by **-846.9 tokens/session** with **10/10** pass (0 regression). | **Shipped** pruned 3-rule structure |
| **[Cognitive Expansion A/B](research/03-cognitive-expansion-and-ablation.md)** | 35 runs (5 arms × 7 engineering tasks) | Baseline (`Arm A`) achieved **7/7** pass, **88.7s** mean, **40.4** mean LOC. **Negative**: Mandatory pre-search (`B`/`D`) added **+47% / +56%** latency and false-triggered on stdlib `T5` with no L3 pass gain. Internal-only (`E`) took **2.5×** time and wrote **1,296 lines of Win64 machine code** on `T6`. | **Retained** baseline `Arm A`; rejected mandatory pre-search |

---

## 5-Minute Quickstart (Antigravity Only)

> **Target host**: This v0.1 release supports **Antigravity** (`~/.gemini/config/`). Cross-host setups (Claude Code / Codex CLI) are intentionally deferred until verified under controlled tests.

1. **Back up** your existing `~/.gemini/config/mcp_config.json`, `rules/`, and `agents/`.
2. **Add Exa MCP**: Copy the `"exa"` block from [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json) into `~/.gemini/config/mcp_config.json` (**UTF-8 without BOM**; set your free API key from [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys), or omit `"headers"` to test anonymously at ~50 calls/day).
3. **Install rules & subagents** (choose English or the Simplified Chinese tested reference edition):
   - English: `instructions/antigravity/*.md` -> `~/.gemini/config/rules/` and `agents/antigravity/*.md` -> `~/.gemini/config/agents/`
   - Simplified Chinese (`zh-CN`): `instructions/antigravity.zh-CN/*.md` -> `~/.gemini/config/rules/` and `agents/antigravity.zh-CN/*.md` -> `~/.gemini/config/agents/`
4. **Verify config health** (zero external dependencies, Python 3.10+):
   ```bash
   python scripts/audit_config.py
   ```
   Confirm `Summary: 0 errors, 0 warnings`.
5. **Restart Antigravity** and run the 2 smoke prompts in [docs/quickstart-antigravity.md](docs/quickstart-antigravity.md).

---

## Repository Map

- **Installable configs**:
  - [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json)
  - English edition: [`instructions/antigravity/`](instructions/antigravity/) · [`agents/antigravity/`](agents/antigravity/)
  - Simplified Chinese reference edition: [`instructions/antigravity.zh-CN/`](instructions/antigravity.zh-CN/) · [`agents/antigravity.zh-CN/`](agents/antigravity.zh-CN/)
  - Tooling & guide: [`scripts/audit_config.py`](scripts/audit_config.py) · [Quickstart Guide](docs/quickstart-antigravity.md)
- **Research reports, rubrics & sanitized structured data**:
  - [01 · Retrieval Infrastructure & Latency](research/01-retrieval-infrastructure.md)
  - [02 · Active Triggering, Rule Generalization & Pruning](research/02-active-triggering-and-pruning.md)
  - [03 · Cognitive Expansion Survey & 35-Run Ablation](research/03-cognitive-expansion-and-ablation.md)
  - [Negative Results, Methodological Traps & Limits](research/negative-results-and-limits.md)
  - [Sanitized Tasks, Rubrics & Structured Metrics (`research/data/`)](research/data/rubrics-and-tasks.md)
  - [Provenance & Sanitization](docs/provenance-and-sanitization.md)

---

## Limitations & Verification Status

- **Release regression scope (`2026-12-05`)**: Both `zh-CN` and `EN` installable editions were verified in isolated `USERPROFILE` environments via `audit_config.py`, `agy mcp list`, and live `agy -p` paired probes (`P1` retrieval routing -> `mcp_exa_web_search_exa` with 0 `search_web`; `P2` DIY framing -> external comparison before class design; `P3` stdlib negative control -> 0 searches; plus `EN` `web-researcher` subagent dispatch -> `mcp_exa_web_fetch_exa`, and unreachable-Exa fallback -> `search_web`). Full 160+ run re-benchmarking of the English translation and live `independent-reviewer` CLI invocation remain un-re-run and are not claimed as equivalent by assumption.
- **No universal claims**: Original studies used small per-cell sample sizes (`n=1` to `n=2`) on a single host/model family (`Gemini 4 Hydrogen` / `Gemini 3.5 Flash Lite`), and disclose fixture flaws (`T3` starter test syntax defect, `T4` docstring hint leakage in Cognitive Expansion).
- **Future scope**: Full runnable task sandboxes and verified cross-host mappings are deferred to a later release once independently tested.

---

## License

MIT — see [LICENSE](LICENSE). External papers, repositories, and tools cited in `research/` remain under their respective original licenses and copyrights.
