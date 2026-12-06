# Research Index & Evidence Map

[中文研究索引](README.zh-CN.md) · [Repository Home](../README.md) · [Negative Results & Limits](negative-results-and-limits.md) · [2026-12-05 Data & Reproduction](data/2026-12-05/README.md) · [v0.1 Rubrics & Metrics](data/rubrics-and-tasks.md)

This archive organizes our empirical studies, engineering pruning case studies, pilots, and explicit negative results. Every claim is graded by its actual evidence tier so readers and agents can locate primary data, reproduce offline checks, and avoid over-extrapolating small-sample or single-host observations.

---

## 1. Evidence Tiers & Epistemic Boundaries

| Evidence Tier | What It Means in This Repository | Covered Work | What It Does **Not** Establish |
| :--- | :--- | :--- | :--- |
| **Controlled Comparison** | Multi-arm runs under documented task prompts, frozen rubrics, and recorded telemetry (`n=1–2` per cell on Windows Antigravity). | [Studies 01–06](#3-chronological-study-ledger-0108) (`226` cumulative recorded runs) | Cross-model / cross-host statistical universality; 226 independent homogeneous samples. |
| **Paused Pilot** | Isolated multi-arm experiment stopped early once key failure couplings and cost thresholds were exposed. | [Study 07](07-long-horizon-reliability-and-convergence.md) (`n=1`/arm, no blind human judging) | Production convergence guarantees across arbitrary tasks or models. |
| **Case Study & Smoke Probes** | Documented real-repo engineering changes (`-892` LOC pruning), `n=1` behavioral probes, and bounded cross-host 4-case review evals. | [Study 08](08-cognitive-calibration-and-evidence-based-pruning.md) (`EVAL-01`–`EVAL-04` on Claude Code & Codex CLI) | Universal domain effectiveness or long-horizon multi-file reuse guarantees. |
| **Operational Engineering Practice** | Synthesized SRE / context / maintenance patterns grounded in local postmortems and primary literature. | [`context-engineering.md`](../docs/context-engineering.md), [`continuous-maintenance.md`](../docs/continuous-maintenance.md), [`research-methods.md`](../docs/research-methods.md) | Controlled multi-arm causal proof for every heuristic. |
| **Research Analogy** | Conceptual framing borrowed from adjacent disciplines (e.g., control-theory `Anti-Windup` in Study 07). | Explicitly tagged inline in [Study 07](07-long-horizon-reliability-and-convergence.md) | Validated runtime orchestrator mechanism. |
| **Negative Results & Corrections** | Discarded mechanisms, experimental confounding, and post-review score/text corrections kept visible rather than silently overwritten. | [`negative-results-and-limits.md`](negative-results-and-limits.md), [`2026-12-05/evidence.md`](data/2026-12-05/evidence.md) | — |

---

## 2. Problem → Evidence → Reusable Outcome Map

Use this map to jump from a concrete agent reliability problem to the underlying evidence and the reusable asset (if any) that survived pruning:

| Core Research Area & Real Problem | Primary Evidence & Tier | Reusable Outcome / Mitigation | Known Boundary |
| :--- | :--- | :--- | :--- |
| **1. Problem Framing & Premise Verification**<br/>Blindly patching non-existent bugs, accepting XY-problem architectures, or looping on failed self-reflections. | [Study 08 §2–3](08-cognitive-calibration-and-evidence-based-pruning.md#2-problem-framing--premise-verification-calibration) *(Literature synthesis + `n=1` probes `PF-1`–`PF-3`)* | Premise check & VoI/reversibility gating in [`decision-boundaries.md`](../instructions/antigravity/decision-boundaries.md); premise-audit clause in [`independent-reviewer.md`](../agents/antigravity/independent-reviewer.md). | `n=1` smoke probes do not guarantee resistance to subtle false premises across all models. |
| **2. Evidence-Based Solving & Reuse-First**<br/>Defaulting to custom DIY code/scripts on common subproblems while over-searching trivial or stdlib-only tasks. | [Study 02](02-active-triggering-and-pruning.md) & [Study 03](03-cognitive-expansion-and-ablation.md) *(Controlled, 44+35 runs)*; [Study 08 §1](08-cognitive-calibration-and-evidence-based-pruning.md#1-default-problem-solving-strategy-research--reuse-first-custom-implementation-last) *(Case study `-892` LOC + `n=1` probes)* | Paired verify-before-DIY / stdlib boundary rules; [`docs/research-methods.md`](../docs/research-methods.md); replaced 2 custom scripts with official `ruff` & native `Git + pytest`. | Read-only planning reuse intent (`--mode plan`) does not guarantee multi-file implementation reuse. |
| **3. Knowledge & Retrieval Hygiene**<br/>Slow redirect-only search, lazy MCP turn explosion, query paradigm lock-in, and always-on rule Context Rot. | [Study 01](01-retrieval-infrastructure.md), [Study 02 §6](02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs), [Study 04](04-domain-blind-spots.md), [Study 05](05-goal-framing-and-implementation.md) *(Controlled)* | [`docs/context-engineering.md`](../docs/context-engineering.md); Antigravity complementary retrieval router & pruned 3-rule core ([setup guide](../docs/quickstart-antigravity.md)); `web-researcher` goal-first brief. | `~4KB` truncation and `trigger: always_on` measurements are specific to Windows Antigravity. |
| **4. Real Acceptance (`Verification ≠ Validation`)**<br/>Unit/syntax tests pass while contracts stay unwired, decoders are missing, or routes silently downgrade. | [Study 06](06-research-to-delivery.md) *(6 paired review runs + 7 case audits)*; [Study 08 §3.3](08-cognitive-calibration-and-evidence-based-pruning.md#33-cross-host-engineering-review-4-case-evaluation-eval-01eval-04-dec-6-2026) *(4-case Claude/Codex eval)* | Portable [`skills/engineering-review/`](../skills/engineering-review/SKILL.md) + [`evals/engineering-review/`](../evals/engineering-review/run_eval.py); [`tools/web_runtime_probe.py`](../tools/web_runtime_probe.py) (L2 staleness-guarded probe); [`adapters/codex/review_receipts.py`](../adapters/codex/review_receipts.py). | L2 probes & receipt checks do not prove business-goal Validation; prompt-level evals inherit user host profiles. |
| **5. Long-Horizon Reliability & Maintenance**<br/>Heavy multi-role harnesses regress pass rates or cost `>2×`; silent config/security drift in local agent setups. | [Study 07](07-long-horizon-reliability-and-convergence.md) *(6-repo + 1-paper audit + paused `n=1` pilot)*; [Study 08 §1.2](08-cognitive-calibration-and-evidence-based-pruning.md#12-real-engineering-case-study-pruning-4-custom-reliability-scripts-after-mature-tool-audit) | [`docs/continuous-maintenance.md`](../docs/continuous-maintenance.md) (4-layer zero-daemon model); [`tools/security_gate.py`](../tools/security_gate.py) (Layer 1 pre-filter); [`scripts/audit_config.py`](../scripts/audit_config.py). | `security_gate.py` is **not** an OS/container sandbox; `Anti-Windup` remains a research analogy only. |

---

## 3. Chronological Study Ledger (01–08)

| Study | Evidence Tier & Scale | Primary Question | Key Outcome (Including Negative / Null Results) | Disposition |
| :--- | :--- | :--- | :--- | :--- |
| **[01 · Retrieval Infrastructure](01-retrieval-infrastructure.md)** | Controlled (Antigravity): 7+2 benchmark, latency dissection, routing A/B, Q1–Q4 | Tool routing, search quality, end-to-end latency & host ceilings | Eager `Exa` (`maxCharacters: 3000`) cut `Q3` `95.3s -> 41.3s`, `100%` direct URLs. **Negative**: lazy `github` MCP overviews regressed `T4` `55.6s -> 95.6s`. | **Shipped** complementary router + Eager Exa |
| **[02 · Triggering & Prompt Pruning](02-active-triggering-and-pruning.md)** | Controlled (Antigravity): 29 + 10 + 44 + 38 + 20 runs | Active triggering, decision flips, rule inheritance & token pruning | Paired `Arm B` hit `2/2` DIY flip, `0%` false triggers (`67.6s` vs `80.6s`); pruning cut `-20.9%` rule tokens (`10/10`). **Negative**: capability map `+43.2%` latency; hook `1/2` flip; abstract `E` `0/2` on `G5`. | **Shipped** `Arm B` + 3-rule core; **discarded** map & hook |
| **[03 · Cognitive Expansion](03-cognitive-expansion-and-ablation.md)** | Controlled ablation (Antigravity): 15-framework survey + 35 runs | When mandatory discovery or internal-only reasoning helps | Baseline `Arm A` hit `7/7`, `88.7s`, `40.4` LOC. **Negative**: mandatory search (`B`/`D`) `+47%/+56%` latency; internal-only `E` `2.5×` time & `1,296` LOC Win64 machine code on `T6`. | **Retained** `Arm A`; rejected mandatory pre-search |
| **[04 · Domain Blind Spots](04-domain-blind-spots.md)** | Controlled (Antigravity): 24 runs (3 arms × 8 tasks) | Discovery blind spots, query framing lock & shallow gates | Structure search surfaced dated signing/accessibility facts (`D4`/`D8`) yet tied baseline (`49/60`) on 6 main open tasks; `S` stayed inside procedural paradigms on `D1`/`D7`. | **Refined** `web-researcher`; rejected always-on checklist |
| **[05 · Goal Framing & Implementation](05-goal-framing-and-implementation.md)** | Controlled (Antigravity): 12 core + 8 follow-ups (20 runs) | Solution-neutral search, fresh-builder handoff & preset contamination | Goal-first arms hit `24/24` Stage 1 (baseline `0/24`). Fresh builder `C` scored `29/32` Stage 2 vs `B` `23/32` (`+46.6%` time vs `A`); injected presets added `+18.5%` time & `+32.1%` input. | **Kept** optional two-stage brief for high-rework tasks only |
| **[06 · Conversion Audit](06-research-to-delivery.md)** | Controlled review (Antigravity): 6 paired runs + 7 qualitative audits | Tracing research -> decision -> delivery & Verification vs Validation | Cut review time `-26.2%` (`84.3s -> 62.2s`) while surfacing missing interfaces (`F1-B`) and unwired manifest fields (`F2-B`). | **Added** conditional clause to `independent-reviewer` & `engineering-review` |
| **[07 · Long-Horizon Convergence & Reliability](07-long-horizon-reliability-and-convergence.md)** | Audit + Paused Pilot: 6 repos + 1 paper + paused `n=1` 4-arm pilot | Failure couplings & ROI of stateful multi-role harnesses | Triggering `route_switch` ≠ convergence (`8/9`); Critic cost `>2×`; codified 5-layer failure model & 5 calibrated boundaries (`Anti-Windup` tagged as analogy only). | **Documented** pilot bounds; rejected heavy state machines |
| **[08 · Problem Framing, Reuse & Pruning](08-cognitive-calibration-and-evidence-based-pruning.md)** | Case study + Probes + Cross-host Eval: `-892` LOC pruning, `n=1` probes, 4-case Claude/Codex eval | Premise verification, reuse-first default & pruning custom scripts | Deleted `anti_slop_gate.py` -> `ruff` & `run_ledger.py` -> `Git+pytest` (`-892` LOC); shrunk 2 bounded glue tools; 4/4 Claude & 4/4 substantive Codex review pass. | **Upgraded** rules/subagents; published `tools/` & hardened evals |

### Four Goal-to-Delivery Breakpoints (Studies 04–06 Synthesis)

| Transition | Observed Evidence | Current Mitigation & Remaining Boundary |
| :--- | :--- | :--- |
| **Goal understanding → query construction** | Baseline searched `0/4` tasks; goal-first conditions hit `24/24` Stage 1 even under preset injection, though presets raised latency (`+18.5%`) and input tokens (`+32.1%`). | Pass desired outcome, I/O shapes, hard constraints, and acceptance targets; omit unverified drafts. Main agent must still detect when research is needed. |
| **Query construction → knowledge acquisition** | Arm `S` searched all 7 open tasks yet stayed inside procedural paradigms on Web Audio/WebGL, tying baseline (`49/60`) on the 6 main tasks while catching dated `D4`/`D8` facts. | Compare mature asset reuse, toolchains/standards, and custom implementation side by side; use authoritative catalogs. Still bounded by source access and budget. |
| **Knowledge acquisition → engineering decision** | A rendering project sidelined earlier material libraries; `F1-B` found layout-aware OCR yet fell back to host OCR with zero install attempts. | Record why major findings were adopted, skipped, or deferred in the project handoff. Evidence-backed fallback remains valid; silent retreat is not. |
| **Engineering decision → actual delivery** | `F2-B` declared a manifest loader with zero runtime consumer; `F2-C` lacked documented decoders; `F4-C-Contam` researched workers and omitted them. | Independent review traces research, decisions, contracts, and real user paths, separating Verification from Validation. Shallow tests still miss domain-specific quality gaps. |

---

## 4. Reproducibility & Verification Guide

| Verification Level | What Can Be Verified | Commands / Entry Points |
| :--- | :--- | :--- |
| **1. Offline Deterministic Recomputation & Fixtures** | Recomputes all 50 run rows, means, relative costs, and score totals from `research/data/2026-12-05/`; checks D5-A tests & F3/F4 fixture SHA-256 hashes. | `python research/data/2026-12-05/recompute.py`<br/>Details: [2026-12-05 Data & Reproduction](data/2026-12-05/README.md) |
| **2. Offline Tool, Adapter & Rubric Unit Tests** | Verifies `security_gate.py`, `web_runtime_probe.py`, `review_receipts.py`, `audit_config.py`, and `engineering-review` mutant/rubric contracts without live LLM calls. | `python -m unittest discover -s tools -v`<br/>`python -m unittest discover -s adapters/codex -v`<br/>`python -m unittest discover -s evals/engineering-review -v`<br/>`python -m unittest discover -s scripts/tests -v` |
| **3. Prompt-Level Cross-Host Behavioral Eval** | Runs `EVAL-01`–`EVAL-04` against `claude`, `codex`, or `agy` in an empty `tmpdir` (isolates workspace files, inherits active user host profile). | `python evals/engineering-review/run_eval.py --runner codex --target current --repeat 1` |
| **4. Host-Dependent Full Replications** | Re-running Studies 01–06 end-to-end requires matching host, model family, clean disposable profiles, and isolated dependency directories. | Protocol & rubrics: [v0.1 rubrics](data/rubrics-and-tasks.md) · [2026-12-05 protocol](data/2026-12-05/README.md#host-dependent-reruns) |
| **5. Historical Case Audits Only** | Private rendering case and redacted closeout observations are traceable by evidence notes only; original private code/hardware is excluded. | [2026-12-05 Evidence & Corrections](data/2026-12-05/evidence.md) |

---

## 5. Counting Rules, Versioning & Corrections Policy

### Counting runs

The comparison ledger contains **176 earlier runs** (29 minimal-principle, 10 decision-autonomy, 44 trigger, 38 generalization, 20 prompt-refactor, and 35 cognitive-expansion) and **50 additional recorded runs** (24 domain, 20 framing, and 6 review), or **226 cumulative recorded runs** across 6 distinct protocols (Studies 01–06). **This is a cumulative protocol log count, not 226 independent homogeneous samples**: per-cell sizes are small (`n=1–2`), the 44 new generation runs and 6 new review runs have different units of analysis (the latter reuse three Framing outputs as review inputs), the 20 framing rows include four environment-compromised repeats, and the 24 domain rows include D6's three all-arms-triggered runs (both remain visible with explicit inference exclusions). Study 07's paused `n=1` pilot, Study 08's `n=1` behavioral smoke probes and 4-case cross-host review eval, Study 01 infrastructure probes, excluded startup failures, installation or release checks, and retrospective case audits are reported separately. A stage, input artifact, score revision, or recheck does not add a run.

### Traceability & Corrections

- **Append-and-annotate, never silently rewrite history**: When post-review audits discover fixture flaws, host contamination, or revised scores, original rows remain intact in `research/data/` with explicit flags and dated correction notes (see [`data/2026-12-05/evidence.md`](data/2026-12-05/evidence.md) and [`negative-results-and-limits.md`](negative-results-and-limits.md)).
- **Separate experimental overlays from production assets**: Historical prompt overlays stay archived in `research/data/`; current production rules, skills, and tools are versioned in `instructions/`, `agents/`, `skills/`, and `tools/` (tracked in [`CHANGELOG.md`](../CHANGELOG.md) and [`docs/provenance-and-sanitization.md`](../docs/provenance-and-sanitization.md)).
