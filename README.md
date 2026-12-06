<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-en-light.svg">
  <img alt="Agent Research Harness — Evidence-driven agent engineering research and reusable reliability library" src="assets/hero-en-light.svg">
</picture>

<br/>

[![Release](https://img.shields.io/github/v/release/ttttsdaf/agent-research-harness?style=flat-square&color=0969da)](https://github.com/ttttsdaf/agent-research-harness/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-1a7f37?style=flat-square)](LICENSE)
[![Studies](https://img.shields.io/badge/Studies-01--08-8250df?style=flat-square)](research/README.md)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-agentskills.io-9a6700?style=flat-square)](skills/engineering-review/SKILL.md)

**[中文说明 (README.zh-CN.md)](README.zh-CN.md)** · [Research Map](#core-research-directions--problem-to-outcome-map) · [Quickstart](#quickstart-pick-what-you-need) · [Evidence & Limits](#empirical-credibility--explicit-boundaries) · [Compatibility](#cross-host--cross-platform-compatibility) · [Repo Map](#repository-map) · [For Agents (`llms.txt`)](llms.txt)

</div>

---

**An evidence-driven agent engineering research repository and reusable reliability library.**

**Agent Research Harness** investigates why capable coding agents still fail between user intent and real delivery—and distills only the interventions that survive empirical testing and pruning into portable skills, bounded verification tools, engineering playbooks, and thin host adapters.

> **Using an AI coding agent to read this repo?** Start with [`llms.txt`](llms.txt) for a compact, structured index of studies, evidence tiers, reusable assets, and offline verification commands.

### Design Choices & Scope (What This Is — and Is Not)

| What This Repository **Is** | What This Repository **Is Not** |
| :--- | :--- |
| **An empirical research ledger & reusable reliability library** covering problem framing, reuse-first solving, knowledge/context hygiene, real acceptance (`Verification ≠ Validation`), and long-horizon reliability. | **Not just an Antigravity search config pack.** Early studies (01–02) began on Antigravity retrieval; the Antigravity adapter now lives as one optional reference layer in [`docs/quickstart-antigravity.md`](docs/quickstart-antigravity.md). |
| **Lightweight, modular, and host-agnostic at the core** (`skills/`, `evals/`, `tools/`, `docs/`), designed to be adopted piecemeal without lock-in. | **Not an agent loop or heavy multi-agent orchestration framework.** We explicitly pruned stateful DAG harnesses, always-on capability maps, and redundant custom scripts when evidence showed negative ROI. |
| **Evidence-graded & falsification-first**, separating controlled comparisons, paused pilots, case studies, operational practices, research analogies, and negative results. | **Not a substitute for OS/container security sandboxes or cross-model statistical guarantees.** Static pre-filters (`security_gate.py`) ≠ sandboxes; L2 probes (`web_runtime_probe.py`) ≠ business Validation; single-host small-sample runs are not extrapolated as universal laws. |

---

## Core Research Directions & Problem-to-Outcome Map

Every reusable asset in this repository traces back to a concrete engineering failure mode and an explicitly graded body of evidence. See [`research/README.md`](research/README.md) for the complete evidence tiers, chronological ledger (Studies 01–08), and reproduction commands.

| Core Direction & Engineering Problem | Primary Evidence (Graded) | Reusable Outcome / Asset | Key Known Limit |
| :--- | :--- | :--- | :--- |
| **1. Problem Framing & Premise Verification**<br/>Blindly patching non-existent bugs, executing XY-problem architectures, or looping on failed self-reflections. | [Study 08 §2–3](research/08-cognitive-calibration-and-evidence-based-pruning.md#2-problem-framing--premise-verification-calibration) *(Literature synthesis + `n=1` probes `PF-1`–`PF-3`)* | Premise-check & VoI/reversibility rules ([`decision-boundaries.md`](instructions/antigravity/decision-boundaries.md)); flawed-premise audit clause in [`independent-reviewer.md`](agents/antigravity/independent-reviewer.md). | `n=1` smoke probes do not guarantee universal resistance to subtle false premises. |
| **2. Evidence-Based Solving & Reuse-First**<br/>Defaulting to custom DIY frameworks/scripts on common subproblems while over-searching trivial or stdlib-only tasks. | [Study 02](research/02-active-triggering-and-pruning.md) & [Study 03](research/03-cognitive-expansion-and-ablation.md) *(Controlled, 44+35 runs)*; [Study 08 §1](research/08-cognitive-calibration-and-evidence-based-pruning.md#1-default-problem-solving-strategy-research--reuse-first-custom-implementation-last) *(Pruning case `-892` LOC)* | Paired *verify-before-DIY / respect-stdlib* boundary (`0%` false triggers on stdlib); [`docs/research-methods.md`](docs/research-methods.md); replaced 2 custom scripts with official `ruff` & native `Git + pytest`. | Read-only planning reuse intent (`--mode plan`) ≠ guaranteed multi-file code reuse. |
| **3. Knowledge Reuse & Context Hygiene**<br/>Query paradigm lock-in, context rot from bloated always-on rules, and slow/noisy retrieval routing. | [Study 01](research/01-retrieval-infrastructure.md), [Study 02 §6](research/02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs), [Study 04](research/04-domain-blind-spots.md), [Study 05](research/05-goal-framing-and-implementation.md) *(Controlled)* | [`docs/context-engineering.md`](docs/context-engineering.md) (progressive disclosure & reset triggers); goal-first `web-researcher` brief; Antigravity retrieval router ([setup guide](docs/quickstart-antigravity.md)). | `~4KB` truncation and `trigger: always_on` measurements apply to Windows Antigravity only. |
| **4. Real Acceptance (`Verification ≠ Validation`)**<br/>Unit/syntax checks pass while manifest contracts stay unwired, decoders are missing, or routes silently downgrade. | [Study 06](research/06-research-to-delivery.md) *(6 paired review runs + 7 case audits)*; [Study 08 §3.3](research/08-cognitive-calibration-and-evidence-based-pruning.md#33-cross-host-engineering-review-4-case-evaluation-eval-01eval-04-dec-6-2026) *(4-case Claude/Codex eval)* | Portable [`skills/engineering-review/`](skills/engineering-review/SKILL.md) + [`evals/engineering-review/`](evals/engineering-review/run_eval.py); [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) (L2 staleness-guarded probe); [`adapters/codex/review_receipts.py`](adapters/codex/review_receipts.py). | L2 probes & structural receipt checks do not prove business-goal Validation. |
| **5. Long-Horizon Reliability & Maintenance**<br/>Stateful multi-role harnesses regress pass rates or cost `>2×`; local agent environments suffer silent config & supply-chain drift. | [Study 07](research/07-long-horizon-reliability-and-convergence.md) *(6-repo + 1-paper audit + paused `n=1` pilot)*; [Study 08 §1.2](research/08-cognitive-calibration-and-evidence-based-pruning.md#12-real-engineering-case-study-pruning-4-custom-reliability-scripts-after-mature-tool-audit) | [`docs/continuous-maintenance.md`](docs/continuous-maintenance.md) (zero-daemon 4-layer model); [`tools/security_gate.py`](tools/security_gate.py) (Layer 1 static pre-filter); [`scripts/audit_config.py`](scripts/audit_config.py). | `security_gate.py` is **not** an OS/container sandbox; `Anti-Windup` is a research analogy only. |

<details>
<summary><strong>Visual Synthesis: Four Failure Points from User Goal to Actual Delivery (Studies 04–06)</strong></summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/breakpoints-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/breakpoints-en-light.svg">
  <img alt="Four failure points from user goal to actual delivery and their on-demand mitigations" src="assets/breakpoints-en-light.svg">
</picture>

See [`docs/research-methods.md`](docs/research-methods.md) for the concrete research brief and independent-review handoff templates.

</details>

---

## Quickstart: Pick What You Need

Adopt only the layer that matches your host and task—no full-stack installation required:

### 1. Install the Portable Engineering Review Skill (`agentskills.io`)

Read-only engineering review skill (Simplified Chinese canonical edition matching its automated mutant/rubric eval suite) installable on `agentskills.io`-compatible hosts:

```bash
npx skills add ttttsdaf/agent-research-harness --skill engineering-review
```

### 2. Run Standalone Verification Tools & Offline Evals (Host-Agnostic)

Zero-daemon CLI utilities with explicit scope boundaries and offline unit tests:

```bash
# Layer 1 offline static pre-filter for third-party skills/repos (NOT an OS/container sandbox)
python tools/security_gate.py path/to/third_party_skill_or_repo

# Layer 2 staleness-guarded headless web probe (requires playwright; offline hash tests use stdlib only; NOT business Validation)
python tools/web_runtime_probe.py path/to/web_dir --out ./probe_out
python tools/web_runtime_probe.py path/to/web_dir --verify-fresh ./probe_out/probe.json

# Codex CLI latest-turn subagent completion receipt verifier (structural existence check only)
python adapters/codex/review_receipts.py path/to/trace.jsonl --required 2

# Offline rubric/mutant unit tests & prompt-level behavioral eval (claude / codex / agy)
python -m unittest discover -s evals/engineering-review -v
python evals/engineering-review/run_eval.py --runner codex --target current --repeat 1
```

### 3. Inspect & Reproduce Research Data Offline

Recompute the 50 dated v0.2 runs, score totals, and relative costs from public JSON data with Python stdlib only:

```bash
python research/data/2026-12-05/recompute.py
```

Full study ledger, evidence tiers, negative results, and host-dependent replication requirements live in [`research/README.md`](research/README.md).

### 4. Host Adapters & Engineering Playbooks

- **Antigravity Reference Adapter** (3 pruned `always_on` rules, eager Exa MCP setup, 2 read-only subagents, UTF-8 BOM/token auditor `scripts/audit_config.py`): see the dedicated **[Antigravity Architecture & Setup Guide](docs/quickstart-antigravity.md)**. *(Claude Code / Codex CLI users can also cherry-pick the premise-verification and reuse-first clauses from [`instructions/antigravity/decision-boundaries.md`](instructions/antigravity/decision-boundaries.md) into `CLAUDE.md` / `AGENTS.md` without the Antigravity YAML frontmatter.)*
- **Host-Agnostic Engineering Playbooks**:
  - [On-demand research & independent review](docs/research-methods.md)
  - [Context engineering & cross-session continuity](docs/context-engineering.md)
  - [Zero-daemon continuous maintenance](docs/continuous-maintenance.md)
  - [Upstream third-party skills & tools index](docs/upstream-skills.md) *(links only; no third-party code bundled)*

---

## Empirical Credibility & Explicit Boundaries

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/evidence-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/evidence-en-light.svg">
  <img alt="Empirical pruning ledger across 226 cumulative recorded runs showing shipped gains vs. discarded negative results" src="assets/evidence-en-light.svg">
</picture>

A primary goal of this repository is **falsifying low-ROI scaffolding**. Our recorded ledger prevented shipping:
- An always-on capability map (`+43.2%` latency, `0` skill reads),
- Mandatory pre-coding external search (`+47%/+56%` latency, false triggers on stdlib tasks),
- A lexical `PreInvocation` hook (`1/2` decision flip, fail-open host contract),
- Abstract-only principles replacing paired boundaries (`0/2` under strong DIY framing vs. `4/4`),
- Lazy `github` MCP routing for repo overviews (`55.6s -> 95.6s`), and
- Two over-built custom reliability scripts (`anti_slop_gate.py` & `run_ledger.py`, deleted for `-892` LOC net in favor of official `ruff` and native `Git + pytest`).

See [`research/negative-results-and-limits.md`](research/negative-results-and-limits.md) for the consolidated negative-results table and methodological traps audit.

### Key Non-Extrapolation & Verification Boundaries

- **Counting rule (`226` runs)**: The `226` recorded runs across Studies 01–06 are a **cumulative protocol log count across 6 distinct protocols** (`176` foundational + `50` goal-to-delivery), **not 226 independent homogeneous samples** (`n=1–2` per cell, 4 environment-compromised `F1` repeats explicitly excluded from isolated timing, and 6 review runs reusing 3 framing outputs). Study 07's paused `n=1` pilot and Study 08's pruning case study, `n=1` probes, and 4-case cross-host eval are reported separately ([counting rules](research/README.md#counting-runs)).
- **Single host & model family for Studies 01–06**: Executed on **Windows Antigravity** with `Gemini 4 Hydrogen` and `Gemini 3.5 Flash Lite`. Do not extrapolate latencies, `~4KB` truncation ceilings, or rule compliance to other hosts or models without re-testing.
- **Language parity**: Original benchmarks ran on Simplified Chinese prompts (`antigravity.zh-CN`). English translations (`antigravity/`) passed isolated config audits, v0.1 `5/5` live `agy -p` smoke probes, and v0.2 package checks, without full 226-run English re-benchmarking.
- **Evaluation isolation (`evals/engineering-review/run_eval.py`)**: Runs prompt-level comparisons in an empty `tmpdir` (isolating workspace `AGENTS.md`/`CLAUDE.md`) while **still inheriting user-level host configs** (`~/.gemini/config/rules/`, `~/.codex/config.toml`, `~/.claude`). Thus `no-skill` reflects the active user profile baseline rather than a clean-room `HOME`.
- **Tool & verifier bounds**: `tools/security_gate.py` is a Layer 1 static pre-filter (not an OS/container sandbox); `tools/web_runtime_probe.py` checks runtime rendering & source freshness (not contract wiring or business Validation); `adapters/codex/review_receipts.py` checks latest-turn structural receipt existence only (not review quality).

### Cross-Host & Cross-Platform Compatibility

| Component | Antigravity (Win) | Codex CLI (Win) | Claude Code (Win) | Kimi Code (Win) | macOS / Linux |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Portable Skill + Eval** (`skills/engineering-review/`, `evals/`) | **Partially verified** (Dec 3 baseline) | **Verified (4-case prompt-level)** (`EVAL-01`–`04` Dec 6 + offline tests) | **Verified (4-case prompt-level)** (`EVAL-01`–`04` Dec 6 + offline tests) | Unsupported (no kimi runner) | Theoretical (`run_eval.py` uses Win CLI paths) |
| **Bounded Thin-Glue Tools** (`tools/security_gate.py`, `tools/web_runtime_probe.py`) | **Tested** (Win Python unit + real-artifact checks) | Host-agnostic CLI | Host-agnostic CLI | Host-agnostic CLI | Theoretical (stdlib / configurable `--channel`; untested) |
| **Subagent Receipt Verifier** (`adapters/codex/review_receipts.py`) | N/A | **Tested** (Codex CLI `0.172.0` JSONL) | N/A | N/A | Theoretical (pure stdlib) |
| **Antigravity Adapter** (`instructions/`, `agents/`, `configs/`, `scripts/audit_config.py`) | **Tested** (226 `zh-CN` runs; `EN` P1–P4b smoke; `7/7` auditor tests) | Deferred (different mechanics) | Deferred (different mechanics) | Deferred | Theoretical (untested) |

---

## Repository Map

- **Research Archive & Reproducible Data (`research/`)**
  - [`research/README.md`](research/README.md) · [`research/README.zh-CN.md`](research/README.zh-CN.md) — Evidence tiers, Problem → Outcome map, Studies 01–08 ledger, and reproduction commands
  - [`research/negative-results-and-limits.md`](research/negative-results-and-limits.md) — Discarded mechanisms, methodological traps & non-extrapolation limits
  - [`research/data/rubrics-and-tasks.md`](research/data/rubrics-and-tasks.md) — v0.1 frozen rubrics & JSON metrics
  - [`research/data/2026-12-05/README.md`](research/data/2026-12-05/README.md) — v0.2 protocol, scores, fixtures, [`recompute.py`](research/data/2026-12-05/recompute.py) & [`evidence.md`](research/data/2026-12-05/evidence.md)
- **Portable Core (`skills/`, `evals/`, `tools/`, `docs/`)**
  - [`skills/engineering-review/`](skills/engineering-review/SKILL.md) — Installable `agentskills.io` read-only engineering review skill (with Codex `agents/openai.yaml`)
  - [`evals/engineering-review/`](evals/engineering-review/run_eval.py) — Offline rubric/mutant unit tests (`test_run_eval.py`) & multi-CLI prompt-level eval runner
  - [`tools/security_gate.py`](tools/security_gate.py) · [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) — Bounded Layer 1 static pre-filter & Layer 2 staleness-guarded web probe + unit tests
  - [`docs/research-methods.md`](docs/research-methods.md) · [`docs/context-engineering.md`](docs/context-engineering.md) · [`docs/continuous-maintenance.md`](docs/continuous-maintenance.md) · [`docs/upstream-skills.md`](docs/upstream-skills.md) — Engineering playbooks & third-party upstream index
- **Thin Host Adapters (`instructions/`, `agents/`, `configs/`, `adapters/`, `scripts/`)**
  - [`docs/quickstart-antigravity.md`](docs/quickstart-antigravity.md) — Antigravity reference adapter architecture, Exa MCP config, installation & rollback
  - [`instructions/antigravity/`](instructions/antigravity/) · [`agents/antigravity/`](agents/antigravity/) *(EN)* and [`instructions/antigravity.zh-CN/`](instructions/antigravity.zh-CN/) · [`agents/antigravity.zh-CN/`](agents/antigravity.zh-CN/) *(zh-CN tested reference)*
  - [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json) · [`scripts/audit_config.py`](scripts/audit_config.py) — Exa MCP template & read-only config/BOM/token auditor
  - [`adapters/codex/review_receipts.py`](adapters/codex/review_receipts.py) — Codex CLI JSONL subagent receipt verifier & unit tests
- **Governance, Indexes & Provenance**
  - [`llms.txt`](llms.txt) — Compact Agent-readable repository index
  - [`CITATION.cff`](CITATION.cff) — Structured citation metadata (rendered by GitHub's *Cite this repository* button)
  - [`CONTRIBUTING.md`](CONTRIBUTING.md) — Evidence corrections, replications, and contribution boundaries
  - [`docs/provenance-and-sanitization.md`](docs/provenance-and-sanitization.md) · [`CHANGELOG.md`](CHANGELOG.md) — Provenance, sanitization audit & release history

---

## Citation & License

- **Cite this repository**: Use GitHub's *"Cite this repository"* button or [`CITATION.cff`](CITATION.cff). When citing a specific study, include the study number, evidence tier, and release tag (e.g., `v0.4.0`).
- **License**: MIT — see [LICENSE](LICENSE). External papers, repositories, and tools cited in `research/` and `docs/` remain under their respective original licenses and copyrights.
