# Continuous Maintenance for Local Agent Environments

> **Evidence Tier**: **Engineering Practice & Local Operational Audit (Dec 6, 2026)** informed by SRE principles, external tooling verification, and real local failure postmortems. This document describes operational engineering patterns rather than a controlled multi-arm LLM experiment.

---

## Core Principle

Do not build a second, heavier system to watch your agent. For individual developers and small teams running local coding agents, **zero-daemon deterministic tools + event-driven triggers + real-incident ratcheting** eliminate the majority of silent drift without adding always-on prompt overhead or background maintenance tax.

---

## 1. Four-Layer Event-Driven Trigger Model (Zero Background Cron)

| Trigger Layer | Entry Condition | Recommended Checks | Failure Policy |
| :--- | :--- | :--- | :--- |
| **1. Pre-Change / Pre-Commit** | Sub-second, 100% offline, `<0.1%` false positives | **Fail-closed** `gitleaks git --staged --redact --no-banner` (exit `1` if binary missing, explicit env bypass only); `ruff check` millisecond anti-slop lint (`S110,BLE001,E722,B011,F401,F631,F841,PLE2502`); `tools/security_gate.py` Layer 1 static scan on third-party skills/repos; `audit_config.py` / L0 `SKILL.md` lint on config or skill edits | **Hard block** |
| **2. Incident Ratchet** | Only after a real, high-cost or recurring failure | Convert the root cause into **one minimal deterministic check** or **one isolated regression test** (never speculatively stockpile synthetic evals) | Promote into Layer 1 or Layer 3 |
| **3. Milestone / Project Closeout** | Phase completion, pause, or handoff | Run read-only workspace check (with `--scan-dir` for active multi-doc projects), verify 3–5 line verified-assets/rejected-routes block, clean temp/backup clutter and dirty Git trees, invoke independent review on critical changes | Block handoff or log residual risk |
| **4. Explicit Low-Frequency Audit** | Monthly or before major host/model upgrades | Run full test suite + native host doctors (`codex doctor`, `claude doctor`); perform a quarterly **risk-aware check review** (keep, downgrade, or prune low-signal checks based on **risk severity, runtime/noise cost, coverage overlap, and alternative safeguards**—never remove security-critical, data-loss, or fail-closed checks solely because they had zero recent triggers) | Advisory list; never an unattended cron |

---

## 2. Deterministic Checks vs. Behavioral Evals (Hard Boundary)

- **Use deterministic tools for deterministic failures**: JSON UTF-8 BOM crashes, missing `trigger: always_on`, broken local Markdown links, dangling host symlinks/junctions, oversized `SKILL.md` (>20 KB compaction risk), staged secret leaks (fail-closed `gitleaks`), silent `except`/dead code (`ruff` single binary, 38–50 ms), Layer 1 static prompt-injection / Bidi Trojan-Source / install-hook pre-filtering (`tools/security_gate.py`), staleness-guarded L2 headless web probes (`tools/web_runtime_probe.py --verify-fresh`), and fake empty-`wait` subagent receipts (`adapters/codex/review_receipts.py`).
- **Explicit security & validation boundaries**: Layer 1 static pre-filters (`tools/security_gate.py`) and dependency directories (`.venv`/`node_modules`) are **never** substitutes for OS/container sandboxing (e.g., Docker `--network=none --read-only`, Dev Containers, or Windows Sandbox) when executing untrusted code. Likewise, L2 runtime probes (`tools/web_runtime_probe.py`) verify rendering and zero console errors, **not** contract wiring or business-goal Validation (`Verification ≠ Validation`).
- **Keep a small, fault-driven behavioral regression set**: Static green lights do not prove behavioral reliability (`Verification ≠ Validation`). Keep minimal offline/paired behavioral suites (e.g., `evals/engineering-review/` with negative-lookahead assertions and rule mutants) to guard against prompt or model-generation regressions.

---

## 3. Explicitly Rejected / Deferred Maintenance Mechanisms

| Mechanism | Why Rejected or Deferred for Local Environments |
| :--- | :--- |
| **Heavy LLMOps Platforms** (Langfuse v3, Arize Phoenix, Braintrust) | Designed for high-concurrency production SaaS (multi-container ClickHouse/Postgres/Redis stacks or cloud lock-in); ops tax vastly exceeds local benefit. |
| **Unattended Desktop Cron Monitors** | Silently break or accumulate unactionable alert fatigue; explicit event/manual triggers with visible denominators (`checked N items, 0 failed`) are more reliable. |
| **Automated Skill Self-Iteration Pipelines** | Local Windows testing showed permission/symlink friction and saturated benchmarks (`0` net gain). |
| **Generic LLM-as-Judge Dashboards** | Expensive, prone to judge drift, and non-actionable (`4.2/5 helpfulness`); prefer deterministic assertions first, then binary Pass/Fail independent review on real diffs. |
| **Cloud-Uploading or Unmaintained Scanners** | `Evalite` (archived); `snyk/agent-scan` (requires token and uploads local configs/skills to cloud); `trufflehog` (AGPL-3.0, online verification by default); `log4brains`/`adr-tools` (stalled). |
