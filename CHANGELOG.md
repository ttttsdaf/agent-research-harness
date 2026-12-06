# Changelog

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
