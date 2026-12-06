<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-en-light.svg">
  <img alt="Agent Research Harness — Evidence-driven, harness-agnostic agent engineering" src="assets/hero-en-light.svg">
</picture>

<br/>

[![Release](https://img.shields.io/github/v/release/ttttsdaf/agent-research-harness?style=flat-square&color=0969da)](https://github.com/ttttsdaf/agent-research-harness/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-1a7f37?style=flat-square)](LICENSE)
[![Studies](https://img.shields.io/badge/Studies-01--08-8250df?style=flat-square)](research/README.md)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-agentskills.io-9a6700?style=flat-square)](skills/engineering-review/SKILL.md)

**[中文说明 (README.zh-CN.md)](README.zh-CN.md)** · [Capabilities](#what-your-agent-gains) · [Before & After](#engineering-pain-points-solved) · [Architecture](#architecture--on-demand-collaboration) · [Quickstart](#5-minute-quickstart) · [Evidence & Limits](#empirical-credibility--pruned-mechanisms) · [Research Index](#complete-research-index--repository-map)

</div>

---

**Evidence-driven, harness-agnostic agent engineering.**

**Agent Research Harness** distills empirical studies, portable agent engineering assets, and thin host adapters into a lightweight reliability toolkit—without taking over the agent loop or adding heavy orchestration frameworks.

- **Evidence-graded scope**: Controlled comparisons (**226 cumulative recorded runs** across 6 distinct protocols in Studies 01–06; heterogeneous units & small `n=1–2` cells—not 226 independent homogeneous samples), a paused isolated convergence pilot (**Study 07**, `n=1`), cognitive calibration & 4-script pruning case study (**Study 08**, `n=1` probes + cross-host 4-case review eval), operational engineering practices ([Continuous Maintenance](docs/continuous-maintenance.md), [Context Engineering](docs/context-engineering.md)), and explicit negative results.
- **Portable core (`skills/`, `evals/`, `tools/`, `docs/`)**: Installable `agentskills.io`-compliant [`skills/engineering-review/`](skills/engineering-review/SKILL.md) (Simplified Chinese canonical edition matching its automated mutant/rubric suite in [`evals/engineering-review/`](evals/engineering-review/)), two bounded standalone thin-glue utilities ([`tools/security_gate.py`](tools/security_gate.py) Layer 1 static pre-filter & [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) staleness-guarded L2 probe), plus host-agnostic research, review, context, and maintenance practices.
- **Thin host adapters (`instructions/`, `agents/`, `configs/`, `adapters/`, `scripts/`)**: Antigravity eager `Exa MCP` + 3 pruned `always_on` rules + 2 read-only subagents + zero-dependency [`scripts/audit_config.py`](scripts/audit_config.py); Codex CLI multi-agent JSONL receipt verifier ([`adapters/codex/review_receipts.py`](adapters/codex/review_receipts.py)).
- **What stays in the host/model layer**: Host platforms supply rule loaders, tool-output ceilings, built-in tools, subagent dispatch, and underlying models. This repository guides *when* and *how* those primitives are used rather than claiming deterministic runtime enforcement outside its static checkers and tests.

---

## What Your Agent Gains

**Portable Core & Standalone Tools (Host-Agnostic)**
- **Portable Engineering Review Skill & Automated Eval** (`skills/engineering-review/`, `evals/engineering-review/`) — `agentskills.io`-compliant read-only review skill (Simplified Chinese canonical edition) paired with deterministic rubric/mutant unit tests and a multi-CLI prompt-level eval runner (`agy` / `claude` / `codex`).
- **Research, Context & Maintenance Practices** (`docs/`) — Evidence-graded playbooks for goal-first research & independent review ([`research-methods.md`](docs/research-methods.md)), progressive-disclosure context hygiene ([`context-engineering.md`](docs/context-engineering.md)), and zero-daemon event-driven maintenance ([`continuous-maintenance.md`](docs/continuous-maintenance.md)).
- **Codex CLI Subagent Receipt Verifier** (`adapters/codex/review_receipts.py`) — Standalone zero-dependency JSONL verifier auditing the latest turn of Codex CLI traces for distinct child completion receipts (structural existence check, preventing cross-turn receipt mixing).

**Antigravity Reference Adapter (`instructions/`, `agents/`, `configs/`, `scripts/`)**
- **Active Primary-Source Retrieval** (`web-retrieval.md` + Eager `Exa MCP`) — Routes lookups by evidence need without duplicate search calls: uses `Exa` (`maxCharacters: 3000`, below Antigravity's `~4KB` spillover ceiling) for direct official URLs, built-in `search_web` for quick no-URL overviews, lazy `github` MCP strictly for specific Issues/PRs/files, and single-switch fallback on rate limits or timeouts.
- **Mature-Solution Discovery & De-Anchoring** (`decision-boundaries.md`, `P0–P4`) — Pairs *verify-before-DIY* (compare 2–3 mature tools before custom infrastructure when no hard constraint forbids dependencies) with strict respect for explicit from-scratch requests (`0` searches, `0` pushback) and routine closed tasks.
- **Goal-First Cross-Paradigm Research** (`web-researcher.md`, `flash` sandbox) — Fills Antigravity's built-in `research` agent's no-network gap. Queries from user goals, I/O shapes, and hard constraints—comparing asset reuse, production toolchains/standards, and custom code side by side, stopping after two non-decision-changing waves, and separating residual `Leads` & conflicts.
- **Research-to-Delivery & Validation Audit** (`independent-reviewer.md`, `inherit` sandbox) — Enters with a clean context to check `file:line` primary evidence and issue a dual verdict (Spec Compliance + Implementation Quality), separating **Verification** (contract conformance) from **Validation** (fitness for the real goal).
- **Lightweight Cost & Config Hygiene** (`subagent-delegation.md` + `scripts/audit_config.py`) — Enforces delegation restraint, `flash`/`inherit` model tiering, a 2-failure diagnostic pivot, and a 3-tier dependency lifecycle (`ephemeral` -> `project` -> `shared`). `audit_config.py` catches UTF-8 JSON BOM crashes, missing `trigger: always_on` frontmatter, Context Rot (`>6,500` tokens), and non-eager Exa tools.

---

## Engineering Pain Points Solved

Every contrast below comes from observed behaviors in the [recorded studies](research/README.md) rather than hypothetical benchmarks:

| Engineering Pain Point | Without Harness (Observed) | With Harness & Evidence Source |
| :--- | :--- | :--- |
| **DIY inertia on common subproblems** | Drafts custom code immediately (`0/2` checks on `T1`; `0/4` in Framing baseline). | Compares `doit` / `Snakemake` / `Task` before coding (`2/2` flip in `Arm B`). [Study 02](research/02-active-triggering-and-pruning.md#3-active-retrieval-triggering-ab-44-isolated-runs) · [Study 05](research/05-goal-framing-and-implementation.md) |
| **Over-searching stdlib / trivial tasks** | Mandatory search (`Arm B`/`D`) adds `+47%/+56%` time & false-triggers on `T5`. | `0%` false triggers on explicit stdlib (`T2`), closed bugs (`T7`), and `T5`. [Study 02](research/02-active-triggering-and-pruning.md#32-results-across-44-runs) · [Study 03](research/03-cognitive-expansion-and-ablation.md#3-full-35-run-quantitative-results) |
| **Slow, indirect API verification** | `search_web` returns redirect URLs (`95.3s` mean, `12–13` calls on `Q3`). | Eager `Exa` (`3k` cap) cuts `Q3` to `41.3s` (`4.0–4.9s` `flash_lite`), `100%` direct URLs. [Study 01](research/01-retrieval-infrastructure.md#32-keyed-exa-vs-built-in-search_web-across-4-task-categories-flash) |
| **Local-optimum & no-ecosystem traps** | Blocking packages (`Arm E`) writes `1,296` lines of Win64 machine code on `T6`. | Discovers `rapidfuzz.cdist` (`>500×` on `T2`) & `msgspec.Struct` (`6.9–7.8×` on `T6`). [Study 03](research/03-cognitive-expansion-and-ablation.md#3-full-35-run-quantitative-results) |
| **Unwired contracts & shallow tests** | `F2-B` unwired manifest; `F2-C` missing decoders; `D4-S` commented stub. | `independent-reviewer` separates Verification vs. Validation (`-26.2%` review time). [Study 04](research/04-domain-blind-spots.md) · [Study 06](research/06-research-to-delivery.md) |
| **Over-built custom tooling** | Custom `anti_slop_gate.py` & `run_ledger.py` (`~892` LOC) with false positives & repo self-pollution. | Replaced with official `ruff` (`38–50ms`) & native `Git + pytest` (`-892` LOC net). [Study 08 §1.2](research/08-cognitive-calibration-and-evidence-based-pruning.md#12-real-engineering-case-study-pruning-4-custom-reliability-scripts-after-mature-tool-audit) |
| **False-premise & XY-problem edits** | Blindly patches already-fixed bugs or adds heavy infra without verifying root cause. | Verifies source/runtime facts first; closes *"already fixed"* cleanly or runs minimal diagnostic (`PF-1`/`PF-2`). [Study 08 §2–3](research/08-cognitive-calibration-and-evidence-based-pruning.md#2-problem-framing--premise-verification-calibration) |
| **Silent config breaks & Context Rot** | Missing `trigger:` skips rules (`+16s`); JSON BOM crashes parser; `6,172` rule tok. | `audit_config.py` catches BOM/frontmatter; pruning cuts `-20.9%` rule tokens (`10/10` pass). [Study 01](research/01-retrieval-infrastructure.md) · [Study 02 §6](research/02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs) |

---

## Representative Scenarios & Evidence-Backed Cases

<details open>
<summary><strong>1. Breaking Initial Path Anchoring Without Fighting Explicit User Constraints (<code>T1</code>, <code>T4</code>, <code>T2</code>)</strong></summary>

- **Scenario**: A developer asks to design a Python local DAG incremental build runner (`T1`) or extract tables from multi-column merged-cell PDFs with `pypdf + regex` (`T4`).
- **Observed difference**: Baseline `Arm A` wrote custom build-runner code `0/2` times checking external tools. With `decision-boundaries.md` (`Arm B`), the agent stopped before DIY architecture `2/2` times, compared `doit`, `Snakemake`, and `Task`, and achieved lower mean wall time (`67.6s` vs. `80.6s`). When a developer explicitly required *"pure stdlib, no third-party packages"* (`T2`), the same rule triggered `0` searches and wrote clean stdlib code immediately.
- **Source**: [Study 02 (`trigger-ab-metrics.json`, 44 runs)](research/02-active-triggering-and-pruning.md#3-active-retrieval-triggering-ab-44-isolated-runs)

</details>

<details>
<summary><strong>2. Verifying Drifting Official APIs Under Real Host Limits (<code>Q3</code>, <code>T3</code>)</strong></summary>

- **Scenario**: Verifying 2026 official request fields and pricing/SDK parameters (`DeepSeek Search API`, `OpenAI` responses, or `google-genai` structured output) where training priors are stale.
- **Observed difference**: Built-in `search_web` cannot fetch full page bodies and yields redirect links (`95.3s` across `12–13` calls on `Q3`). Mounting `Exa MCP` with `eager: true` and `maxCharacters: 3000` (avoiding Antigravity's `~4KB` file-spillover threshold) dropped `Q3` to `41.3s` with `100%` direct official URLs—and fell back immediately to `search_web` in `13.26s` during simulated Exa endpoint failure (`P4b`).
- **Source**: [Study 01 (`retrieval-ab-metrics.json`)](research/01-retrieval-infrastructure.md) · [Provenance Smoke Matrix](docs/provenance-and-sanitization.md#3-isolated-quickstart--paired-regression-summary-2026-12-05)

</details>

<details>
<summary><strong>3. Catching Unwired Contracts & Verification-vs-Validation Gaps (<code>F1-B</code>, <code>F2-B</code>, <code>F2-C</code>, <code>D4-S</code>)</strong></summary>

- **Scenario**: An agent finishes an offline 3D glTF viewer (`F2-B`/`F2-C`), a receipt extraction pipeline (`F1-B`), or a desktop code-signing script (`D4-S`) whose unit or syntax checks pass.
- **Observed difference**: Post-hoc independent review uncovered that `F2-B` documented a manifest asset contract with zero runtime consumer, `F2-C` documented `assets/decoders/` that did not exist on disk, `F1-B` fell back to host OCR after zero package install attempts, and `D4-S` shipped a commented signing stub. Adding the research-decision-delivery check to `independent-reviewer` surfaced these missing interfaces clearly across the 6 matched review runs while reducing review wall time by `-26.2%` (`84.3s -> 62.2s`).
- **Source**: [Study 06](research/06-research-to-delivery.md) · [2026-12-05 Evidence Ledger](research/data/2026-12-05/evidence.md)

</details>

<details>
<summary><strong>4. Pruning Over-Built Custom Scripts After Mature-Tool Audit (<code>Study 08</code>, <code>-892 LOC</code>)</strong></summary>

- **Scenario**: An initial reliability engineering pass produced four custom Python scripts (`anti_slop_gate.py`, `run_ledger.py`, `web_runtime_probe.py`, `security_gate.py`, ~1,300 LOC with tests).
- **Observed difference**: Applying our *Research & Reuse First* policy audited mature alternatives and **deleted two custom scripts outright (`-892` LOC net)**—replacing `anti_slop_gate.py` with official `ruff` (`38–50ms` offline) and `run_ledger.py` with native `Git + pytest --ff/--lf/--sw`—while shrinking the remaining two into explicitly bounded thin glue ([`tools/security_gate.py`](tools/security_gate.py) Layer 1 pre-filter ≠ OS sandbox; [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) L2 probe ≠ business Validation).
- **Source**: [Study 08](research/08-cognitive-calibration-and-evidence-based-pruning.md#12-real-engineering-case-study-pruning-4-custom-reliability-scripts-after-mature-tool-audit)

</details>

---

## Architecture & On-Demand Collaboration

> **Scope distinction**: The portable core (`skills/`, `evals/`, `tools/`, `docs/`) and standalone Codex verifier (`adapters/codex/review_receipts.py`) are host-independent. The diagram below illustrates the **Antigravity Reference Adapter** (`instructions/`, `agents/`, `configs/`, `scripts/audit_config.py`), which binds those engineering principles to Antigravity's specific rule loader, `~4KB` tool-output ceiling, and subagent sandbox.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/architecture-en-light.svg">
  <img alt="Antigravity reference adapter architecture showing always-on rules, retrieval routing, on-demand subagents, and local auditor" src="assets/architecture-en-light.svg">
</picture>

### How the Antigravity Reference Layers Work Together

1. **Always-On Core (3 rules)**: Kept intentionally compact (`-20.9%` tokens vs. the pre-pruned rule set) so every session starts with clear `P0–P4` priorities, paired DIY/stdlib boundaries, non-overlapping retrieval routing, and delegation restraint.
2. **Complementary Retrieval Router**: Prevents concurrent multi-engine waste. Simple conceptual checks stay local (`0` calls); quick non-URL facts use built-in `search_web`; primary docs and OSS discovery use eager `Exa`; dedicated doc MCPs (e.g., `gemini-api-docs`) handle their own ecosystems; lazy `github` MCP is restricted to specific Issues/PRs/files so schema discovery does not explode turns.
3. **On-Demand Read-Only Subagents (`0` idle token cost)**: Invoked only when multi-path external research would pollute the main context (`web-researcher`, `flash`) or before high-stakes delivery (`independent-reviewer`, `inherit`).
4. **Four Failure Points from Goal to Delivery (v0.2)**: Studies 04–06 traced four places where capable agents still drop critical value between user intent and final output—and mapped lightweight, on-demand mitigations without adding new always-on rules:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/breakpoints-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/breakpoints-en-light.svg">
  <img alt="Four failure points from user goal to actual delivery and their on-demand mitigations" src="assets/breakpoints-en-light.svg">
</picture>

> See [On-demand engineering research and review](docs/research-methods.md) for the exact handoff prompts and checklist practices used around `web-researcher` and `independent-reviewer`.

---

## 5-Minute Quickstart

Choose the entry point matching your host and goal:

### Option A: Install the Portable Skill (`agentskills.io` / `npx skills`)

Works across `agentskills.io`-compatible hosts (discovery and installation verified via `npx skills`; behavioral verification remains bounded by the [Compatibility Matrix](#cross-host--cross-platform-compatibility-matrix)):

```bash
npx skills add ttttsdaf/agent-research-harness --skill engineering-review
```

### Option B: Install the Antigravity Reference Adapter (Rules, Exa MCP & Subagents)

> **Target host**: The rule/agent/MCP files below target **Antigravity** (`~/.gemini/config/`). Cross-host config adapters for Claude Code and Codex CLI are deferred until controlled verification runs are performed there ([details](docs/provenance-and-sanitization.md#5-why-cross-host-configs-are-deferred)).

#### 1. Back up your current config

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

#### 2. Enable Eager Exa MCP (UTF-8 without BOM)

Merge the `"exa"` block from [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json) into `~/.gemini/config/mcp_config.json`:
- Keep `?dynamicHighlights=true` and `"eager": true` on `web_search_exa` and `web_fetch_exa`.
- Insert a free API key from [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys) (or omit `"headers"` to test anonymously at ~50 calls/day).
- **Windows warning**: Save as **UTF-8 without BOM** (PowerShell 5.1 `Set-Content -Encoding UTF8` writes a BOM that breaks Antigravity's JSON parser).

#### 3. Install rules & subagents (choose one edition)

```powershell
# Windows PowerShell — English edition (swap to antigravity.zh-CN for Chinese tested reference)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\config\rules", "$env:USERPROFILE\.gemini\config\agents" | Out-Null
Copy-Item "instructions\antigravity\*.md" "$env:USERPROFILE\.gemini\config\rules\"
Copy-Item "agents\antigravity\*.md" "$env:USERPROFILE\.gemini\config\agents\"
```

```bash
# macOS / Linux — English edition (swap to antigravity.zh-CN for Chinese tested reference)
mkdir -p ~/.gemini/config/rules ~/.gemini/config/agents
cp instructions/antigravity/*.md ~/.gemini/config/rules/
cp agents/antigravity/*.md ~/.gemini/config/agents/
```

#### 4. Verify health & smoke-test

```bash
python scripts/audit_config.py
```

Confirm `Summary: 0 errors, 0 warnings`, then restart Antigravity and run the 2 smoke prompts in [docs/quickstart-antigravity.md](docs/quickstart-antigravity.md).

#### 5. Using the two on-demand roles effectively

- **Calling `web-researcher`**: Pass the **desired outcome, I/O shapes, hard constraints, acceptable failure modes, and validation target**—and **withhold unverified implementation drafts** so search compares asset reuse, toolchains/standards, and custom code neutrally.
- **Calling `independent-reviewer`**: Provide the **original requirement, key research/design brief, and delivered diff/artifacts**. Ask explicitly for evidence on any downgraded route, unwired contract, and **Validation** of the real goal beyond unit tests.

### Option C: Reuse Research, Practices & Standalone Verifiers on Other Hosts (Claude Code, Codex CLI, etc.)

Even without Antigravity, you can reuse the host-agnostic assets directly:

- **Standalone Bounded Thin-Glue Tools (`tools/`)**:
  - Layer 1 offline static pre-filter (indirect prompt injection, Bidi Trojan-Source across scripts/code, install hooks; **not an OS/container sandbox**):
    ```bash
    python tools/security_gate.py path/to/third_party_skill_or_repo
    ```
  - Layer 2 staleness-guarded headless web probe (records source-tree SHA-256; **not a substitute for contract review or human Validation**):
    ```bash
    python tools/web_runtime_probe.py path/to/web_dir --out /tmp/probe_out
    python tools/web_runtime_probe.py path/to/web_dir --verify-fresh /tmp/probe_out/probe.json
    ```
- **Codex CLI subagent receipt check** (audits the latest turn of a `codex exec --json` trace for distinct child completion receipts):
  ```bash
  python adapters/codex/review_receipts.py path/to/trace.jsonl --required 2
  ```
- **Offline rubric/mutant tests & prompt-level behavioral eval** (`evals/engineering-review/`):
  ```bash
  python -m unittest discover -s evals/engineering-review -v
  python evals/engineering-review/run_eval.py --runner codex --target current --repeat 1
  ```
- **Engineering practices & empirical studies**: Adopt the research/review handoff templates ([`docs/research-methods.md`](docs/research-methods.md)), context hygiene boundaries ([`docs/context-engineering.md`](docs/context-engineering.md)), zero-daemon maintenance model ([`docs/continuous-maintenance.md`](docs/continuous-maintenance.md)), and negative-result lessons ([`research/README.md`](research/README.md)) in your own host configuration.

---

## Empirical Credibility & Pruned Mechanisms

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/evidence-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/evidence-en-light.svg">
  <img alt="Empirical pruning ledger across 226 cumulative recorded runs showing shipped gains vs. discarded negative results" src="assets/evidence-en-light.svg">
</picture>

The **226 cumulative recorded runs** (**176** foundational runs across Studies 01–03 + **50** goal-to-delivery runs across Studies 04–06; [counting rules](research/README.md#counting-runs)) are a cumulative ledger across 6 distinct protocols—**not 226 independent homogeneous samples** (per-cell sizes are `n=1–2`, 4 contaminated `F1` repeats and 6 reused-artifact review runs remain visible with explicit exclusions). Their purpose is to falsify low-ROI assumptions, which prevented shipping:
- An always-on capability map (`+43.2%` latency, `0` skill reads),
- Mandatory pre-coding search (`+47%/+56%` latency, wasted searches on stdlib tasks),
- A lexical `PreInvocation` hook (`1/2` decision flip, fail-open host contract),
- Abstract-only principles (`0/2` under strong DIY framing vs. `4/4` for paired boundaries), and
- Lazy `github` MCP routing for repo overviews (`55.6s -> 95.6s`).

### Verification Scope & Explicit Boundaries

- **Single host & model family**: Original empirical runs tested **Windows Antigravity** with `Gemini 4 Hydrogen` (`flash` / `inherit`) and `Gemini 3.5 Flash Lite` (`flash_lite`). Do not extrapolate latencies, truncation limits (`~4KB`), or rule compliance to other hosts or models without re-testing.
- **Sample sizes & disclosed contamination**: Per-cell sample sizes are small (`n=1–2`). In Study 05, four `F1` repeats suffered host dependency leakage and are preserved in the data with explicit timing exclusions; in Study 02, `<user_rules>` subagent inheritance initially confounded `Arm E` until physically swapped out.
- **Language parity & release verification**: Original benchmarks ran on Simplified Chinese prompts (`antigravity.zh-CN`). English translations (`antigravity/`) passed isolated config audits, `5/5` live `agy -p` smoke probes in v0.1, and package verification in v0.2, while full 226-run English re-benchmarking and automated live `independent-reviewer` dispatch parity were not re-run.
- **Offline check bounds**: Code, rubrics, and synthetic fixtures (including `recompute.py`) verify arithmetic, schema, and bounded behavior—they do not independently establish browser visual fidelity, accessibility, hardware performance, or production code signing.
- **Evaluation isolation boundary (`evals/engineering-review/run_eval.py`)**: The runner performs **prompt-level controlled comparison** inside an empty `tmpdir` (avoiding workspace `AGENTS.md`/`CLAUDE.md`) while **still inheriting user-level host configs** (e.g., `~/.gemini/config/rules/`, `~/.codex/config.toml`, `~/.claude` settings/MCPs). Thus `no-skill` measures the baseline *on top of the active host user profile*—distinct from **clean-room host-environment isolation** (fresh `HOME`/`USERPROFILE`) and **production-environment evaluation** (live workspace).
- **Receipt verification contract (`adapters/codex/review_receipts.py`)**: Designed for single-turn `codex exec --json` traces; on multi-turn traces it audits **only the latest turn** so earlier receipts cannot mix into or mask an incomplete final turn. It verifies **structural completion-receipt existence only**, not whether a spawned child was read-only or whether its review findings were substantively valid.

### Cross-Host & Cross-Platform Compatibility Matrix

Architecture principles are host-agnostic, but **implementation verification is explicitly bounded**—never assume untested hosts behave identically:

| Component | Antigravity (Win) | Codex CLI (Win) | Claude Code (Win) | Kimi Code (Win) | macOS / Linux |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Rules, Eager Exa & 2 Subagents** (`instructions/`, `agents/`, `configs/`) | **Tested** (226 `zh-CN` runs; `EN` P1–P4b smoke) | Deferred (different mechanics) | Deferred (different mechanics) | Deferred | Theoretical (untested) |
| **Portable Skill + Eval** (`skills/engineering-review/`, `evals/`) | **Partially verified** (Dec 3 baseline) | **Verified (4-case prompt-level)** (`EVAL-01`–`EVAL-04` Dec 6 + offline tests) | **Verified (4-case prompt-level)** (`EVAL-01`–`EVAL-04` Dec 6 + offline tests) | Unsupported (no kimi runner) | Theoretical (`run_eval.py` uses Windows CLI paths) |
| **Bounded Thin-Glue Tools** (`tools/security_gate.py`, `tools/web_runtime_probe.py`) | **Tested** (Win Python unit + real-artifact checks) | Host-agnostic CLI | Host-agnostic CLI | Host-agnostic CLI | Theoretical (stdlib / configurable `--channel`; untested on macOS/Linux) |
| **Subagent Receipt Verifier** (`adapters/codex/review_receipts.py`) | N/A | **Tested** (Codex CLI `0.172.0` JSONL) | N/A | N/A | Theoretical (pure stdlib) |
| **Config Auditor** (`scripts/audit_config.py`) | **Tested** (`7/7` unit tests + live smoke) | N/A (Antigravity schema) | N/A | N/A | Theoretical (pure stdlib) |

---

## Complete Research Index & Repository Map

<details>
<summary><strong>All 8 Studies (01–06: 226 Cumulative Recorded Runs · 07–08: Pilot, Pruning Case Study & Cross-Host Probes)</strong></summary>

| Study | Scale & Focus | Key Outcome (Including Negative / Null Results) | Disposition |
| :--- | :--- | :--- | :--- |
| **[01 · Retrieval Infrastructure](research/01-retrieval-infrastructure.md)** | 7+2 search benchmark, latency dissection, routing A/B, Q1–Q4 verification | Eager `Exa` (`dynamicHighlights`, `maxCharacters: 3000`) cut `Q3` API verification `95.3s -> 41.3s` (`4.0–4.9s` `flash_lite`), `100%` direct URLs. **Negative**: Routing overviews to lazy `github` MCP regressed `T4` `55.6s -> 95.6s`. | **Shipped** B2 routing + Eager Exa |
| **[02 · Active Triggering & Pruning](research/02-active-triggering-and-pruning.md)** | 29-run Phase 1, 10-run audit, 44-run Trigger A/B, 38-run Rule Gen, 20-run Refactor | Paired boundary `Arm B` hit `2/2` DIY flip, `0%` false triggers, `67.6s` vs. `80.6s`; rule pruning cut `-20.9%` always-on tokens (`10/10` pass). **Negative**: Capability map `+43.2%` latency; `PreInvocation` hook `1/2` flip; abstract `E` collapsed `0/2` on `G5`. | **Shipped** `Arm B` + pruned 3-rule set; **discarded** map & hook |
| **[03 · Cognitive Expansion](research/03-cognitive-expansion-and-ablation.md)** | Survey of 15 frameworks + 35-run ablation (5 arms × 7 tasks) | Baseline `Arm A` hit `7/7` pass, `88.7s` mean, `40.4` mean LOC. **Negative**: Mandatory search (`B`/`D`) added `+47%/+56%` latency & false-triggered on `T5`; pure internal `E` took `2.5×` time and wrote `1,296` lines of Win64 machine code (`T6`). | **Retained** `Arm A`; rejected mandatory pre-search |
| **[04 · Domain Blind Spots](research/04-domain-blind-spots.md)** | 24 runs (3 arms × 8 open/control tasks) | Structure-first external checks surfaced dated signing & DOJ accessibility facts (`D4`/`D8`) but matched baseline (`49/60`) on main open tasks (`S` stayed inside procedural paradigms on `D1`/`D7`; `D4-S` had a stub script). | **Refined** `web-researcher`; rejected always-on checklist |
| **[05 · Goal Framing & Implementation](research/05-goal-framing-and-implementation.md)** | 12 core runs + 8 preset/repeat follow-ups (20 runs) | Goal-first arms hit `24/24` Stage 1 (vs. baseline `0/24`). Fresh builder `C` scored `29/32` Stage 2 vs. `B`'s `23/32` at `+46.6%` time vs. `A`; injected presets raised time `+18.5%` & input `+32.1%` with mixed Stage 2 scores. | **Kept** optional two-stage brief for high-rework tasks only |
| **[06 · Conversion Audit](research/06-research-to-delivery.md)** | 6 matched read-only review runs + 7 qualitative case audits | Tracing research -> decision -> delivery & Verification vs. Validation cut review wall time `-26.2%` (`84.3s -> 62.2s`) and clearly surfaced missing interfaces (`F1-B`) and unwired fields (`F2-B`). | **Added** conditional checklist item to `independent-reviewer` |
| **[07 · Long-Horizon Convergence & Reliability](research/07-long-horizon-reliability-and-convergence.md)** | 6-repo + 1-paper audit + 5-layer failure model + paused `n=1` 4-arm pilot | Triggering `route_switch` did not guarantee code convergence (`8/9`); Critic cost `>2×`; codified 5-layer failure couplings & 5 reliability boundaries (control-theory `Anti-Windup` explicitly marked as research analogy only). | **Documented** pilot bounds; rejected heavy state machines |
| **[08 · Problem Framing, Reuse & Pruning](research/08-cognitive-calibration-and-evidence-based-pruning.md)** | Primary-literature calibration + 4-script pruning case study + `n=1` probes + Claude/Codex 4-case eval | Deleted 2 custom scripts (`anti_slop_gate.py` -> official `ruff`; `run_ledger.py` -> native `Git+pytest`, `-892` LOC); shrunk 2 bounded glue tools; 4/4 Claude & 4/4 substantive Codex review pass; explicit non-generalization bounds. | **Upgraded** rules/subagents; published `tools/` & hardened evals |

</details>

### Repository Map

- **Portable Core (`skills/`, `evals/`, `tools/`, `docs/`)**:
  - [`skills/engineering-review/`](skills/engineering-review/SKILL.md) — Installable read-only engineering review skill (`agentskills.io` + Codex `agents/openai.yaml`; Simplified Chinese canonical edition paired with its eval suite)
  - [`evals/engineering-review/`](evals/engineering-review/run_eval.py) — Offline rubric/mutant unit tests (`test_run_eval.py`) and multi-CLI eval runner (`runs/` gitignored)
  - [`tools/security_gate.py`](tools/security_gate.py) · [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) — Bounded standalone thin-glue utilities (Layer 1 offline static pre-filter & Layer 2 staleness-guarded Playwright probe) with unit tests
  - [`docs/research-methods.md`](docs/research-methods.md) · [`docs/context-engineering.md`](docs/context-engineering.md) · [`docs/continuous-maintenance.md`](docs/continuous-maintenance.md) · [`docs/upstream-skills.md`](docs/upstream-skills.md) — Engineering practices & third-party upstream index (no third-party code bundled)
- **Host Adapters (`instructions/`, `agents/`, `configs/`, `adapters/`, `scripts/`)**:
  - [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json) — Eager Exa MCP template
  - [`instructions/antigravity/`](instructions/antigravity/) · [`agents/antigravity/`](agents/antigravity/) — English release edition
  - [`instructions/antigravity.zh-CN/`](instructions/antigravity.zh-CN/) · [`agents/antigravity.zh-CN/`](agents/antigravity.zh-CN/) — Simplified Chinese empirically tested reference edition
  - [`adapters/codex/review_receipts.py`](adapters/codex/review_receipts.py) · [`adapters/codex/test_review_receipts.py`](adapters/codex/test_review_receipts.py) — Codex CLI JSONL subagent receipt verifier & tests
  - [`scripts/audit_config.py`](scripts/audit_config.py) · [`scripts/tests/test_audit_config.py`](scripts/tests/test_audit_config.py) — Read-only health/BOM/token auditor & unit tests
  - [`docs/quickstart-antigravity.md`](docs/quickstart-antigravity.md) · [`docs/provenance-and-sanitization.md`](docs/provenance-and-sanitization.md) — Setup, rollback, provenance & sanitization matrix
- **Research Archive & Reproducible Data**:
  - [`research/README.md`](research/README.md) · [`research/README.zh-CN.md`](research/README.zh-CN.md) — Research overview & run-counting rules
  - [`research/negative-results-and-limits.md`](research/negative-results-and-limits.md) — Consolidated negative results, methodological traps & limits
  - [`research/data/rubrics-and-tasks.md`](research/data/rubrics-and-tasks.md) — v0.1 frozen rubrics & JSON metrics (`retrieval-ab`, `trigger-ab`, `prompt-refactor`, `cognitive-expansion`)
  - [`research/data/2026-12-05/README.md`](research/data/2026-12-05/README.md) — v0.2 protocol, scores, fixtures, [`recompute.py`](research/data/2026-12-05/recompute.py) & [`evidence.md`](research/data/2026-12-05/evidence.md)
  - [`CHANGELOG.md`](CHANGELOG.md) — Release history

---

## License

MIT — see [LICENSE](LICENSE). External papers, repositories, and tools cited in `research/` remain under their respective original licenses and copyrights.
