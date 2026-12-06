# Changelog

## v0.4.0 · 2026-12-06

- **Cognitive & Problem-Solving Calibration (`instructions/`, `agents/`)**:
  - Upgrade bilingual `decision-boundaries.md` (`EN` & `zh-CN`) with **Problem Framing & Premise Verification** (verify premises against source/runtime facts before editing, treat *"already fixed / no change needed"* as a valid outcome, hold 2–3 competing hypotheses with minimal falsifying diagnostics, VoI/reversibility gating) and **Default Problem-Solving Strategy** (*Research & Reuse First, Custom Implementation Last* grounded in NASA SWE-033/027, CMMI DAR, RepoReuse, and Self-RAG/Adaptive-RAG), plus explicit `Verification ≠ Validation` delivery checks.
  - Update bilingual `web-researcher.md` (surface counterexamples/deprecation and correct contradicted premises) and `independent-reviewer.md` (flag blind execution of flawed premises / XY-problems and unnecessary edits).
- **Study 08 & Expanded Study 07 (`research/`)**:
  - Add [`research/08-cognitive-calibration-and-evidence-based-pruning.md`](research/08-cognitive-calibration-and-evidence-based-pruning.md) covering the **4-script evidence-based pruning case study** (deleting custom `anti_slop_gate.py` -> official `ruff` and `run_ledger.py` -> native `Git + pytest`, net `-892` LOC; shrinking two thin glue tools), 4 empirically falsified problem-framing anti-patterns, `n=1` RepoReuse & problem-framing smoke probes, and cross-host 4-case `engineering-review` results (Claude Code 4/4, Codex CLI 4/4 substantive pass)—with explicit non-generalization bounds.
  - Expand [`research/07-long-horizon-reliability-and-convergence.md`](research/07-long-horizon-reliability-and-convergence.md) with the 5-layer Joint Cognitive Reliability Model and 6 primary failure couplings (explicitly separating verified evidence from control-theory analogies).
- **Standalone Thin-Glue Tools & Hardened Evals (`tools/`, `evals/`, `docs/`)**:
  - Publish zero-dependency Layer 1 offline static pre-filter [`tools/security_gate.py`](tools/security_gate.py) (scanning `.md/.txt/.yaml/.sh/.ps1` + `.py/.js/.ts/.jsx/.tsx/.mjs/.cjs` for Bidi Trojan-Source with exact line numbers, indirect prompt injection, `package.json`/`setup.py`/`pyproject.toml` hooks, `os.walk` pruning, 2 MB cap) and cross-platform staleness-guarded L2 probe [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) (`--verify-fresh` SHA-256 guard, configurable `--channel`), both with unit tests and explicit safety/validation boundaries.
  - Harden `evals/engineering-review/{cases.json,test_run_eval.py}` after cross-host 4-case evaluation and independent review (preventing non-conclusion `"校验/单测不通过"` false matches, adding `EVAL-02` strict approve prohibition, keeping `strict` contract unweakened).
  - Update `docs/continuous-maintenance.md`, `docs/context-engineering.md`, `docs/provenance-and-sanitization.md`, bilingual READMEs, and research indices.

本版发布 2026-12-06 完成的认知校准、默认求解策略与长程可靠性工程化公开成果：升级双语核心规则与子代理（问题认知与前提核验、研究/复用优先默认求解策略、`Verification ≠ Validation`）；新增研究 08（含 4 项自研脚本循证裁剪净删 892 行的真实工程案例、4 类已证伪反模式、`n=1` 行为探针及 Claude/Codex 跨宿主 4 题实测，明示不泛化边界）并补齐研究 07 五层失效耦合体系；开源两个经边界收缩的独立薄胶水工具（`tools/security_gate.py` 与 `tools/web_runtime_probe.py` 及其单测）并加固工程审查评测口径。

## v0.3.1 · 2026-12-06

- **Evaluator & Verifier Hardening**:
  - Reject `--repeat < 1`, `--workers < 1`, `--timeout < 1`, unknown `--cases` IDs, and zero-job/zero-result runs in `evals/engineering-review/run_eval.py` (never returning exit `0` on empty runs); add negative and mocked normal-run CLI regression tests.
  - Explicitly document prompt-level vs. host-environment vs. production evaluation isolation boundaries in `run_eval.py` and READMEs (disclosing user-profile global rule/MCP inheritance for `no-skill`).
  - Fix cross-turn receipt mixing in `adapters/codex/review_receipts.py` by auditing only the latest turn and clearly bounding verification to structural completion-receipt existence rather than substantive review validity; add multi-turn regression tests.
- **Maintenance Policy & Study 07 Provenance**:
  - Replace the blanket 3-month check deletion rule in `docs/continuous-maintenance.md` with risk-aware quarterly review (forbidding removal of security-critical or fail-closed checks solely due to zero triggers).
  - Restore pinned commit SHAs, file paths, and GitHub permalinks for all 6 audited repositories in `research/07-long-horizon-reliability-and-convergence.md`, plus explicit disclosure where the anonymous companion repo URL for `arXiv:2605.23574` was not retained.
- **Public Usability, Research Index & Counting Clarity**:
  - Restructure English and Simplified Chinese READMEs with three parallel Quickstart paths (Portable Skill, Antigravity Reference Adapter, and Other Hosts), clearly separate Antigravity reference architecture from the portable core, add the complete Studies 01–07 table to `research/README.zh-CN.md`, and clarify that `226` is a cumulative recorded run count across 6 protocols rather than 226 independent homogeneous samples.
  - Refresh Hero, Architecture, and Evidence SVGs to align with `v0.3.1` positioning and evidence bounds.

本版落实对 `v0.3.0` 独立静态审查的七项核实与修复：拦截 `run_eval.py` 零任务空跑误报并明示提示词级评估隔离边界；修复 `review_receipts.py` 跨回合回执混用并界定存在性校验契约；修正持续维护安全检查裁剪规则；补齐研究 07 全部 6 个上游仓的固定提交与源码永久链接；调整双语 README 三路并列入口、架构图边界与 226 累计运行口径。

## v0.3.0 · 2026-12-06

- **Positioning & Decoupling**: Evolve repository framing to *Evidence-driven, harness-agnostic agent engineering*, explicitly separating the portable core (`skills/`, `evals/`, `docs/`), thin host adapters (`instructions/`, `agents/`, `configs/`, `adapters/`, `scripts/`), and evidence-graded research archive.
- **Portable Engineering Review Skill & Eval Suite**: Publish `skills/engineering-review/` (`agentskills.io` + Codex `agents/openai.yaml`, Simplified Chinese canonical edition) alongside its offline rubric/mutant unit tests (`evals/engineering-review/test_run_eval.py`) and Codex CLI JSONL subagent receipt verifier (`adapters/codex/review_receipts.py`). Ignore local `evals/**/runs/` logs in `.gitignore`.
- **Study 07 & Engineering Practice Docs**: Add `research/07-long-horizon-reliability-and-convergence.md` (6-repo + 1-paper audit, paused `n=1` pilot with explicit bounds, and 5 calibrated reliability judgments), `docs/continuous-maintenance.md`, `docs/context-engineering.md`, and `docs/upstream-skills.md` (links only, no third-party code bundled).
- **Compatibility Matrix & Provenance Fixes**: Add explicit Cross-Host & Cross-Platform Compatibility Matrix to both READMEs and update `docs/provenance-and-sanitization.md`.

本版将项目定位升级为“基于实证、独立于具体 Harness 的通用 Agent 工程体系”，新增可安装的 `skills/engineering-review/`、客观化评测套件、Codex 子代理回执校验器、研究 07（长程收敛试点与可靠性校准）及持续维护/上下文工程实践指南，并补齐跨宿主兼容性矩阵。

## v0.2.0 · 2026-12-05

- Publish 50 dated run records, covering 24 domain-discovery runs, 20 goal-framing and implementation runs, and 6 matched review runs. Add original protocol components, frozen rubrics, reviewed scores, selected synthetic fixtures, evidence and an offline recomputation command. Keep contaminated runs and negative results visible.
- Document four failure points from goal interpretation to delivery. Separate directly reproducible checks, host-dependent replications and private historical case evidence.
- Sync the two Antigravity agent roles in English and Simplified Chinese. `web-researcher` compares approaches from the user's goal and constraints. `independent-reviewer` checks cross-artifact consistency, evidence for downgrades and Verification versus Validation.
- Add on-demand research and review guidance. The existing install tree and always-on rules still apply. Experimental overlays live in the research archive.

本版增加三项研究的 50 条运行记录、冻结评分表、修正证据、可复算脚本和合成复现样本。双语子代理同步到生产定稿，补充从目标出发的跨范式研究，以及交付审查中的契约、降级依据和实际目标验证。

[Research overview](research/README.md) · [中文研究概览](research/README.zh-CN.md) · [Data and reproduction](research/data/2026-12-05/README.md)

## v0.1.0 · 2026-12-05

Initial Antigravity harness release. Includes eager Exa MCP, always-on retrieval and delegation boundaries, two bilingual subagents, a configuration auditor, and foundational retrieval and cognitive-expansion studies. [v0.1.0 release](https://github.com/ttttsdaf/agent-research-harness/releases/tag/v0.1.0)
