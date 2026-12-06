<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-zh-light.svg">
  <img alt="Agent Research Harness — 实证驱动的 Agent 工程研究与可复用可靠性能力库" src="assets/hero-zh-light.svg">
</picture>

<br/>

[![Release](https://img.shields.io/github/v/release/ttttsdaf/agent-research-harness?style=flat-square&color=0969da)](https://github.com/ttttsdaf/agent-research-harness/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-1a7f37?style=flat-square)](LICENSE)
[![Studies](https://img.shields.io/badge/Studies-01--08-8250df?style=flat-square)](research/README.zh-CN.md)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-agentskills.io-9a6700?style=flat-square)](skills/engineering-review/SKILL.md)

**[English README](README.md)** · [研究导航](#核心研究方向与问题到成果导航) · [快速使用](#快速使用按需取用) · [实证与边界](#实证可信度与明确边界) · [兼容性矩阵](#跨宿主与跨平台兼容性) · [仓库导览](#仓库导览) · [Agent 索引 (`llms.txt`)](llms.txt)

</div>

---

**实证驱动的 Agent 工程研究与可复用可靠性能力库（Evidence-driven agent engineering research & reusable reliability library）。**

**Agent Research Harness** 聚焦一个核心问题：技术上已经很强的编程 Agent，为什么在“用户真实意图 → 实际可靠交付”之间仍然频繁出错？本仓库通过受控实证研究、工程案例复盘与主动裁剪，只把经受住检验的低成本可靠性能力沉淀为可移植 Skill、有界校验工具、工程实践指南与轻薄宿主适配层。

> **如果你是正在阅读本仓库的 AI Coding Agent**：请直接读取 [`llms.txt`](llms.txt)，可一次性获取仓库定位、证据分级、可复用资产与离线验证命令的紧凑索引。

### 设计取舍与适用边界（它是什么，不是什么）

| 本仓库**是什么** | 本仓库**不是什么** |
| :--- | :--- |
| **实证研究账本与可复用可靠性能力库**：覆盖问题认知、循证求解、知识与上下文卫生、真实验收（`Verification ≠ Validation`）与长程可靠性五大方向。 | **不是早期的 Antigravity 搜索增强配置包**。早期研究 01–02 确实起步于 Antigravity 检索，但 Antigravity 适配层现已收口为可选参考实现，详见专项文档 [`docs/quickstart-antigravity.md`](docs/quickstart-antigravity.md)。 |
| **宿主无关、可按需摘取的轻量化核心**（`skills/`、`evals/`、`tools/`、`docs/`），支持单点复用而不绑定整套环境。 | **不是接管 Agent Loop 的重型多代理编排框架**。凡是实测收益为负或维护税过高的机制（状态机编排、常驻能力地图、冗余自研脚本）均已主动裁剪淘汰。 |
| **按证据强度分级的诚实记录**：严格区分受控对照、暂停试点、真实裁剪案例、工程实践、研究类比与负面结果。 | **不是 OS/容器安全沙箱，也不提供跨模型普适定律**。静态预检（`security_gate.py`）≠ 安全沙箱；L2 探针（`web_runtime_probe.py`）≠ 业务目标 Validation；单宿主小样本结论绝不外推。 |

---

## 核心研究方向与问题到成果导航

本仓库中每一项留存的可复用能力，都能沿“实际问题 → 分级研究证据 → 可复用成果”双向追溯。完整证据分级、研究 01–08 编年总账与复现命令见 [`research/README.zh-CN.md`](research/README.zh-CN.md)。

| 核心研究方向与实际工程问题 | 主要研究证据（已分级） | 留存的可复用成果 / 资产 | 关键已知边界 |
| :--- | :--- | :--- | :--- |
| **1. 问题认知与前提核验**<br/>盲从错误归因强行打补丁、顺从 XY-Problem 引入重架构、在失败上下文中重复自我反思。 | [研究 08 §2–3](research/08-cognitive-calibration-and-evidence-based-pruning.md#2-problem-framing--premise-verification-calibration) *（一手文献校准 + `n=1` 探针 `PF-1`–`PF-3`）* | 前提核验与 VoI/可逆性边界（[`decision-boundaries.md`](instructions/antigravity.zh-CN/decision-boundaries.md)）；[`independent-reviewer.md`](agents/antigravity.zh-CN/independent-reviewer.md) 的错前提核查条款。 | `n=1` 冒烟探针不保证在所有模型上均能抵御隐蔽错误前提。 |
| **2. 循证求解与复用优先**<br/>遇到常见子问题默认手写框架或冗余脚本，而在简单/纯标准库任务上又容易过度检索。 | [研究 02](research/02-active-triggering-and-pruning.md)、[研究 03](research/03-cognitive-expansion-and-ablation.md) *（受控对照，44+35 场）*；[研究 08 §1](research/08-cognitive-calibration-and-evidence-based-pruning.md#1-default-problem-solving-strategy-research--reuse-first-custom-implementation-last) *（裁剪案例净删 `892` 行）* | 成对“先查证再自研 / 尊重纯手写”边界（纯标准库 `0%` 误触发）；[`docs/research-methods.md`](docs/research-methods.md#中文方法)；以官方 `ruff` 与原生 `Git + pytest` 取代 2 项自研脚本。 | 只读规划态（`--mode plan`）的复用意识 ≠ 多文件实施必然复用。 |
| **3. 知识复用与上下文卫生**<br/>查询陷入单一范式、常驻规则膨胀引发 Context Rot、检索通道慢且噪音大。 | [研究 01](research/01-retrieval-infrastructure.md)、[研究 02 §6](research/02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs)、[研究 04](research/04-domain-blind-spots.md)、[研究 05](research/05-goal-framing-and-implementation.md) *（受控对照）* | [`docs/context-engineering.md`](docs/context-engineering.md)（渐进披露与重置时机）；目标优先 `web-researcher` 简报；Antigravity 互补检索路由（[专项接入指南](docs/quickstart-antigravity.md)）。 | `~4KB` 截断与 `trigger: always_on` 实测仅针对 Windows Antigravity。 |
| **4. 真实验收（`Verification ≠ Validation`）**<br/>单测与语法全过，但清单契约未接线、声明解码器缺失或路线静默降级。 | [研究 06](research/06-research-to-delivery.md) *（6 场配对审查 + 7 组案例复核）*；[研究 08 §3.3](research/08-cognitive-calibration-and-evidence-based-pruning.md#33-cross-host-engineering-review-4-case-evaluation-eval-01eval-04-dec-6-2026) *（Claude/Codex 4 题实测）* | 便携 [`skills/engineering-review/`](skills/engineering-review/SKILL.md) + [`evals/engineering-review/`](evals/engineering-review/run_eval.py)；[`tools/web_runtime_probe.py`](tools/web_runtime_probe.py)（防过期 L2 探针）；[`adapters/codex/review_receipts.py`](adapters/codex/review_receipts.py)。 | L2 探针与回执存在性校验均不等于业务目标 Validation。 |
| **5. 长程可靠性与零常驻维护**<br/>状态机式多角色编排拉低通过率或成本翻倍；本地环境出现配置静默失效与供应链风险。 | [研究 07](research/07-long-horizon-reliability-and-convergence.md) *（6 开源仓 + 1 论文审计 + 暂停 `n=1` 试点）*；[研究 08 §1.2](research/08-cognitive-calibration-and-evidence-based-pruning.md#12-real-engineering-case-study-pruning-4-custom-reliability-scripts-after-mature-tool-audit) | [`docs/continuous-maintenance.md`](docs/continuous-maintenance.md)（四层零常驻触发模型）；[`tools/security_gate.py`](tools/security_gate.py)（Layer 1 静态预检）；[`scripts/audit_config.py`](scripts/audit_config.py)。 | `security_gate.py` **不是** OS/容器沙箱；`Anti-Windup` 仅为研究类比。 |

<details>
<summary><strong>图解综述：从用户目标到实际交付的四个断点（研究 04–06 综合）</strong></summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/breakpoints-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/breakpoints-zh-light.svg">
  <img alt="从目标理解到实际交付的四个断点及对应按需缓解机制" src="assets/breakpoints-zh-light.svg">
</picture>

具体研究简报与独立审查交接模板见 [`docs/research-methods.md`](docs/research-methods.md#中文方法)。

</details>

---

## 快速使用：按需取用

根据你的宿主与需求选择对应入口，无需整套安装：

### 1. 安装可移植通用工程审查 Skill（`agentskills.io`）

符合 `agentskills.io` 规范的只读工程审查 Skill（简体中文权威版，与其自动化 mutant/判据评测套件一一对应）：

```bash
npx skills add ttttsdaf/agent-research-harness --skill engineering-review
```

### 2. 运行独立有界校验工具与离线评测（宿主无关）

零常驻 CLI 工具，均附带明确能力边界与离线单元测试：

```bash
# Layer 1 离线静态安全预检（扫描第三方 Skill/仓库；不替代 OS/容器安全沙箱）
python tools/security_gate.py path/to/third_party_skill_or_repo

# Layer 2 防过期无头 Web 探针（运行需 playwright，离线哈希单测仅需标准库；通过不等于业务目标 Validation）
python tools/web_runtime_probe.py path/to/web_dir --out ./probe_out
python tools/web_runtime_probe.py path/to/web_dir --verify-fresh ./probe_out/probe.json

# Codex CLI 最新回合子代理完成回执校验（仅校验结构化回执存在性）
python adapters/codex/review_receipts.py path/to/trace.jsonl --required 2

# 离线判据/mutant 单测与多 CLI 提示词级行为评测（claude / codex / agy）
python -m unittest discover -s evals/engineering-review -v
python evals/engineering-review/run_eval.py --runner codex --target current --repeat 1
```

### 3. 离线核查与复现研究数据

仅用 Python 标准库即可复算 2026-12-05 公开数据中的 50 条运行记录、分数总计与相对成本：

```bash
python research/data/2026-12-05/recompute.py
```

完整研究编年总账、证据分级、负面结果与宿主依赖复现条件见 [`research/README.zh-CN.md`](research/README.zh-CN.md)。

### 4. 宿主适配层与工程实践指南

- **Antigravity 参考适配层**（3 份去重 `always_on` 规则、Eager Exa MCP 配置、2 个只读专职子代理、UTF-8 BOM/Token 自检脚本 `scripts/audit_config.py`）：完整架构图、参数细节、安装与回退步骤见专项文档 **[Antigravity 参考适配架构与安装指南](docs/quickstart-antigravity.md)**。*（Claude Code / Codex CLI 用户也可去掉 YAML frontmatter，直接摘取 [`instructions/antigravity.zh-CN/decision-boundaries.md`](instructions/antigravity.zh-CN/decision-boundaries.md) 中的前提核验与复用优先条款写入 `CLAUDE.md` / `AGENTS.md`。）*
- **宿主无关工程实践指南**：
  - [按需研究与独立审查方法](docs/research-methods.md#中文方法)
  - [上下文工程与跨会话连续性](docs/context-engineering.md)
  - [零常驻持续维护实践](docs/continuous-maintenance.md)
  - [第三方上游 Skill 与工具索引](docs/upstream-skills.md) *（仅收录外链，不打包第三方代码）*

---

## 实证可信度与明确边界

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/evidence-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/evidence-zh-light.svg">
  <img alt="226 条累计运行记录实证取舍账本：保留收益项与主动裁剪淘汰项" src="assets/evidence-zh-light.svg">
</picture>

本仓库的核心价值之一在于**证伪低收益脚手架**。实测证据阻止了以下机制进入生产配置：
- 常驻能力地图（耗时 `+43.2%`，Skill 主动读取仍为 `0`），
- 强制前置外部探索规则（耗时 `+47%/+56%`，在标准库负对照上误触发联网），
- 词法 `PreInvocation` Hook（决策翻转仅 `1/2`，受限于宿主 fail-open 与跨轮残留），
- 用纯抽象原则替代具体成对边界（强诱导自研 `G5` 退化至 `0/2`），
- 将仓库概览导向懒加载 `github` MCP（`T4` 从 `55.6s` 恶化至 `95.6s`），以及
- 两项过度自研的可靠性脚本（`anti_slop_gate.py` 与 `run_ledger.py`，净删 `892` 行并替换为官方 `ruff` 与原生 `Git + pytest`）。

完整负面结果汇总与方法学陷阱审计见 [`research/negative-results-and-limits.md`](research/negative-results-and-limits.md)。

### 关键不可外推与验证边界

- **运行计数口径（`226` 条）**：研究 01–06 的 `226` 条记录是**跨 6 套不同协议的累计运行记账数**（历史 `176` + 后期 `50`），**而非 226 个同口径独立有效样本**（单元样本量 `n=1–2`，含 4 次已剔除隔离计时的环境污染重复运行，及 6 场复用产物的审查对照）。研究 07 的暂停 `n=1` 试点与研究 08 的裁剪案例、`n=1` 探针及跨宿主 4 题评测均单独报告（[统一计数口径](research/README.zh-CN.md#累计运行口径)）。
- **单宿主与单模型族（研究 01–06）**：全部原始受控实验在 **Windows Antigravity** 上基于 `Gemini 4 Hydrogen` 与 `Gemini 3.5 Flash Lite` 完成；不要将耗时、`~4KB` 截断阈值或规则遵循率直接外推至其他宿主或模型。
- **双语对等边界**：原始实验使用简体中文提示词（`antigravity.zh-CN`）。英文版（`antigravity/`）已通过隔离配置自检、v0.1 `5/5` 实机 `agy -p` 探针与 v0.2 发布包校验，未全量重跑 226 场英文基准。
- **评估隔离边界（`evals/engineering-review/run_eval.py`）**：在空 `tmpdir` 中做提示词级对照（隔离工作区 `AGENTS.md`/`CLAUDE.md`），但**仍继承用户级宿主全局配置**（`~/.gemini/config/rules/`、`~/.codex/config.toml`、`~/.claude`），因此 `no-skill` 测得的是叠加用户当前配置后的基线，而非全新 `HOME` 洁净室。
- **工具与校验器边界**：`tools/security_gate.py` 为 Layer 1 静态预检（非 OS/容器沙箱）；`tools/web_runtime_probe.py` 仅验证渲染与源码防过期（不证明契约接线与业务目标 Validation）；`adapters/codex/review_receipts.py` 仅校验最新回合结构化回执存在性（不评判审查质量）。

### 跨宿主与跨平台兼容性

| 资产 / 能力 | Antigravity (Win) | Codex CLI (Win) | Claude Code (Win) | Kimi Code (Win) | macOS / Linux |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **通用 Skill + 客观 Eval**（`skills/engineering-review/`、`evals/`） | **部分验证**（12-03 基线） | **已验证（4 题提示词级）**（12-06 `EVAL-01`–`04` + 离线单测） | **已验证（4 题提示词级）**（12-06 `EVAL-01`–`04` + 离线单测） | 暂不支持（无 kimi runner） | 理论兼容（`run_eval.py` 含 Win CLI 路径） |
| **有界薄胶水工具**（`tools/security_gate.py`、`tools/web_runtime_probe.py`） | **已实测**（Win Python 单测 + 真实产物） | 宿主无关 CLI | 宿主无关 CLI | 宿主无关 CLI | 理论兼容（纯标准库 / 可配 `--channel`，未实测） |
| **子代理回执校验**（`adapters/codex/review_receipts.py`） | 不适用 | **已实测**（Codex CLI `0.172.0` JSONL） | 不适用 | 不适用 | 理论兼容（纯标准库） |
| **Antigravity 参考适配层**（`instructions/`、`agents/`、`configs/`、`scripts/audit_config.py`） | **已实测**（zh-CN 226 场；EN P1–P4b 冒烟；`7/7` 自检单测） | 暂缓（机制不同） | 暂缓（机制不同） | 暂缓 | 理论兼容（未实测） |

---

## 仓库导览

- **研究归档与可复现数据（`research/`）**
  - [`research/README.zh-CN.md`](research/README.zh-CN.md) · [`research/README.md`](research/README.md) — 证据分级、问题→成果导航、研究 01–08 总账与复现命令
  - [`research/negative-results-and-limits.md`](research/negative-results-and-limits.md) — 负面结果汇总、方法学陷阱与不可外推边界
  - [`research/data/rubrics-and-tasks.md`](research/data/rubrics-and-tasks.md) — v0.1 冻结评分标准与结构化 JSON 指标
  - [`research/data/2026-12-05/README.md`](research/data/2026-12-05/README.md) — v0.2 协议、分数、合成样本、[`recompute.py`](research/data/2026-12-05/recompute.py) 与 [`evidence.md`](research/data/2026-12-05/evidence.md)
- **可移植通用核心（`skills/`、`evals/`、`tools/`、`docs/`）**
  - [`skills/engineering-review/`](skills/engineering-review/SKILL.md) — 符合 `agentskills.io` 的只读工程审查 Skill（配 Codex `agents/openai.yaml`）
  - [`evals/engineering-review/`](evals/engineering-review/run_eval.py) — 离线判据/mutant 单测（`test_run_eval.py`）与多 CLI 评测脚本
  - [`tools/security_gate.py`](tools/security_gate.py) · [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) — Layer 1 离线静态预检 & Layer 2 防过期无头 Web 探针及配套单测
  - [`docs/research-methods.md`](docs/research-methods.md#中文方法) · [`docs/context-engineering.md`](docs/context-engineering.md) · [`docs/continuous-maintenance.md`](docs/continuous-maintenance.md) · [`docs/upstream-skills.md`](docs/upstream-skills.md) — 工程实践指南与第三方生态索引
- **轻薄宿主适配层（`instructions/`、`agents/`、`configs/`、`adapters/`、`scripts/`）**
  - [`docs/quickstart-antigravity.md`](docs/quickstart-antigravity.md) — Antigravity 参考适配架构图、Exa MCP 配置、安装与回退指南
  - [`instructions/antigravity/`](instructions/antigravity/) · [`agents/antigravity/`](agents/antigravity/) *（英文版）* 与 [`instructions/antigravity.zh-CN/`](instructions/antigravity.zh-CN/) · [`agents/antigravity.zh-CN/`](agents/antigravity.zh-CN/) *（中文实证参考版）*
  - [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json) · [`scripts/audit_config.py`](scripts/audit_config.py) — Exa MCP 示例配置与只读配置/BOM/Token 自检脚本
  - [`adapters/codex/review_receipts.py`](adapters/codex/review_receipts.py) — Codex CLI JSONL 子代理回执校验器与单测
- **治理、索引与溯源**
  - [`llms.txt`](llms.txt) — 面向外部 AI Agent 的紧凑仓库索引
  - [`CITATION.cff`](CITATION.cff) — 结构化引用元数据（支持 GitHub 原生 *Cite this repository*）
  - [`CONTRIBUTING.md`](CONTRIBUTING.md) — 研究勘误、复现提交与贡献边界说明
  - [`docs/provenance-and-sanitization.md`](docs/provenance-and-sanitization.md) · [`CHANGELOG.md`](CHANGELOG.md) — 版本溯源、脱敏审计与更新记录

---

## 引用与许可证

- **引用本仓库**：可通过 GitHub 页面侧栏的 *"Cite this repository"* 或 [`CITATION.cff`](CITATION.cff) 引用；引用具体研究时建议注明研究编号、证据层级与发布版本号（如 `v0.4.0`）。
- **许可证**：本仓库自身代码与文档采用 **MIT** 协议（见 [LICENSE](LICENSE)）；`research/` 与 `docs/` 中引用的第三方论文、开源仓库与工具均保留其各自原始版权与许可证。
