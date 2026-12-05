# Agent Research Harness

[中文说明 (README.zh-CN.md)](README.zh-CN.md)

**Evidence-backed web retrieval configs, active decision-triggering rules, specialized subagents, and controlled ablation studies for Antigravity.**

This repository ships two things together:
1. **Ready-to-use Antigravity configuration** (`Exa MCP` eager setup, 3 focused `always_on` rules, 2 read-only subagents in both English and Simplified Chinese reference editions, and a zero-dependency Python config auditor).
2. **The empirical evidence behind the configuration** across 226 comparison runs on Antigravity, with frozen rubrics, per-run metrics, regressions and discarded mechanisms. [Run-count definition](research/README.md#counting-runs)

## v0.2.0 · From goal to delivery

The new studies cover 24 domain blind-spot runs, 20 goal-framing and implementation runs, and 6 matched review runs. They trace four failure points from interpreting the goal through constructing queries, discovering domain knowledge, making engineering decisions and delivering the result. Active search sometimes stayed within the wrong approach, good research could coexist with weaker implementation, and passing tests could miss professional quality. The two updated roles address these gaps when invoked. [Research overview](research/README.md) · [Data and reproduction](research/data/2026-12-05/README.md) · [Changelog](CHANGELOG.md)

---

## Core Empirical Findings (Positive & Negative Results)

> **Provenance & scope**: The table summarizes v0.1 research. Original runs used Simplified Chinese rules on Windows Antigravity. Each phase, model and verification status is tracked in [Provenance & Sanitization](docs/provenance-and-sanitization.md) and [Negative Results & Limits](research/negative-results-and-limits.md).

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

> **Target host**: The installable configuration is for **Antigravity** (`~/.gemini/config/`). Other hosts require separate verification.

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
  - [04 · Domain Blind Spots](research/04-domain-blind-spots.md) · [05 · Goal Framing and Implementation](research/05-goal-framing-and-implementation.md) · [06 · Research-to-Delivery Audit](research/06-research-to-delivery.md)
  - [Negative Results, Methodological Traps & Limits](research/negative-results-and-limits.md)
  - [Sanitized Tasks, Rubrics & Structured Metrics (`research/data/`)](research/data/rubrics-and-tasks.md)
  - [Provenance & Sanitization](docs/provenance-and-sanitization.md) · [On-Demand Research and Review](docs/research-methods.md)

---

## Limitations & Verification Status

- **Verification scope**: The [provenance record](docs/provenance-and-sanitization.md) distinguishes v0.1 live smoke tests, v0.2 package verification and the 50 original recorded runs. The study evidence does not establish language or host parity in every task.
- **Sample and validity**: The new work uses one model and small cohorts. The aggregate includes follow-up runs with explicit inference exclusions. Code, rubric or fixture tests alone cannot establish visual quality, accessibility, production signing or in-browser performance.

---

## License

MIT — see [LICENSE](LICENSE). External papers, repositories, and tools cited in `research/` remain under their respective original licenses and copyrights.
