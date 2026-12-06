# 研究索引与证据地图

[English Research Index](README.md) · [仓库首页](../README.zh-CN.md) · [负面结果与局限](negative-results-and-limits.md) · [2026-12-05 数据与复现](data/2026-12-05/README.md) · [v0.1 评分标准与指标](data/rubrics-and-tasks.md)

本目录汇总项目的受控对照实验、真实工程裁剪案例、试点观察与显式负面结果。所有结论均按**证据层级**明确分级，便于外部读者与 Agent 快速定位原始数据、执行离线复现，并避免将小样本或单宿主观测过度外推。

---

## 1. 证据分级与边界说明

| 证据层级 | 在本仓库中的含义 | 对应内容 | 明确**不能**证明的事项 |
| :--- | :--- | :--- | :--- |
| **受控对照实验（Controlled Comparison）** | 在固定任务提示词、冻结评分表与遥测记录下开展的多臂对照（Windows Antigravity，单元样本量 `n=1–2`）。 | [研究 01–06](#3-研究编年总账0108)（累计 `226` 条运行记录） | 跨模型/跨宿主统计普适性；226 个同口径独立样本。 |
| **中途暂停试点（Paused Pilot）** | 在暴露关键失效耦合与成本阈值后主动叫停的隔离多臂试点。 | [研究 07](07-long-horizon-reliability-and-convergence.md)（`n=1`/臂，无人类盲审） | 任意任务或模型上的生产级收敛保证。 |
| **案例观察与行为探针（Case Study & Probes）** | 真实仓库的循证裁剪案例（净删 `892` 行）、`n=1` 行为冒烟探针与跨宿主 4 题审查实测。 | [研究 08](08-cognitive-calibration-and-evidence-based-pruning.md)（Claude Code / Codex CLI `EVAL-01`–`EVAL-04`） | 跨领域普适有效或长程多文件实施阶段必然复用。 |
| **工程实践（Operational Practice）** | 结合本地故障复盘与一手外部文献整理的 SRE、上下文与维护模式。 | [`context-engineering.md`](../docs/context-engineering.md)、[`continuous-maintenance.md`](../docs/continuous-maintenance.md)、[`research-methods.md`](../docs/research-methods.md#中文方法) | 每条实践均经过独立多臂因果对照。 |
| **研究类比（Research Analogy）** | 借用相邻学科的启发式视角（如研究 07 中的控制论 `Anti-Windup`）。 | 在 [研究 07](07-long-horizon-reliability-and-convergence.md) 内联明示标注 | 已经实证验证的运行时编排模块。 |
| **负面结果与勘误（Negative Results & Corrections）** | 被主动淘汰的机制、实验混淆及复核后修订的分数/结论，保留原貌而不静默覆盖。 | [`negative-results-and-limits.md`](negative-results-and-limits.md)、[`2026-12-05/evidence.md`](data/2026-12-05/evidence.md) | — |

---

## 2. 实际问题 → 研究证据 → 可复用成果导航

按你要解决的 Agent 可靠性问题，直接定位对应研究证据与留存下来的可复用资产：

| 核心研究方向与实际问题 | 主要证据与层级 | 产出的可复用成果 / 缓解机制 | 已知边界 |
| :--- | :--- | :--- | :--- |
| **1. 问题认知与前提核验**<br/>盲从错误归因强行打补丁、顺从 XY-Problem 引入重架构、在失败上下文中重复自我反思。 | [研究 08 §2–3](08-cognitive-calibration-and-evidence-based-pruning.md#2-problem-framing--premise-verification-calibration) *（一手文献校准 + `n=1` 探针 `PF-1`–`PF-3`）* | [`decision-boundaries.md`](../instructions/antigravity.zh-CN/decision-boundaries.md) 的前提核验与 VoI/可逆性门控；[`independent-reviewer.md`](../agents/antigravity.zh-CN/independent-reviewer.md) 的错前提核查条款。 | `n=1` 冒烟探针不能证明在所有模型上均能抵御隐蔽错误前提。 |
| **2. 循证求解与复用优先**<br/>遇到常见子问题默认手写框架或冗余脚本，而在简单/纯标准库任务上又容易过度检索。 | [研究 02](02-active-triggering-and-pruning.md)、[研究 03](03-cognitive-expansion-and-ablation.md) *（受控对照，44+35 场）*；[研究 08 §1](08-cognitive-calibration-and-evidence-based-pruning.md#1-default-problem-solving-strategy-research--reuse-first-custom-implementation-last) *（真实裁剪 `-892` 行 + `n=1` 探针）* | 成对“先查证再自研 / 尊重纯手写”规则；[`docs/research-methods.md`](../docs/research-methods.md#中文方法)；用官方 `ruff` 与原生 `Git + pytest` 替代 2 项自研脚本。 | 只读规划态（`--mode plan`）的复用意识不等于多文件编码落地必然复用。 |
| **3. 知识复用与上下文卫生**<br/>跳转链接检索慢、懒加载 MCP 轮次爆炸、查询陷入单一范式、常驻规则膨胀导致 Context Rot。 | [研究 01](01-retrieval-infrastructure.md)、[研究 02 §6](02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs)、[研究 04](04-domain-blind-spots.md)、[研究 05](05-goal-framing-and-implementation.md) *（受控对照）* | [`docs/context-engineering.md`](../docs/context-engineering.md)；Antigravity 互补检索路由与精简三规则（[接入指南](../docs/quickstart-antigravity.md)）；`web-researcher` 目标优先简报。 | `~4KB` 截断与 `trigger: always_on` 实测仅适用于 Windows Antigravity。 |
| **4. 真实验收（`Verification ≠ Validation`）**<br/>单测和语法全过，但契约未接线、声明解码器缺失或路线静默降级。 | [研究 06](06-research-to-delivery.md) *（6 场配对审查 + 7 组案例复核）*；[研究 08 §3.3](08-cognitive-calibration-and-evidence-based-pruning.md#33-cross-host-engineering-review-4-case-evaluation-eval-01eval-04-dec-6-2026) *（Claude/Codex 4 题实测）* | 便携 [`skills/engineering-review/`](../skills/engineering-review/SKILL.md) + [`evals/engineering-review/`](../evals/engineering-review/run_eval.py)；[`tools/web_runtime_probe.py`](../tools/web_runtime_probe.py)（防过期 L2 探针）；[`adapters/codex/review_receipts.py`](../adapters/codex/review_receipts.py)。 | L2 探针与回执校验均不等于业务目标 Validation；提示词级评测继承用户宿主全局配置。 |
| **5. 长程可靠性与零常驻维护**<br/>重型多角色编排拉低通过率或成本翻倍；本地环境出现配置静默失效与供应链风险。 | [研究 07](07-long-horizon-reliability-and-convergence.md) *（6 开源仓 + 1 论文审计 + 暂停 `n=1` 试点）*；[研究 08 §1.2](08-cognitive-calibration-and-evidence-based-pruning.md#12-real-engineering-case-study-pruning-4-custom-reliability-scripts-after-mature-tool-audit) | [`docs/continuous-maintenance.md`](../docs/continuous-maintenance.md)（四层零常驻触发模型）；[`tools/security_gate.py`](../tools/security_gate.py)（Layer 1 静态预检）；[`scripts/audit_config.py`](../scripts/audit_config.py)。 | `security_gate.py` **不是** OS/容器沙箱；`Anti-Windup` 仅为研究类比。 |

---

## 3. 研究编年总账（01–08）

| 研究专题 | 证据层级与实验规模 | 核心问题 | 主要结论（含负面结果 / 淘汰项） | 最终处置 |
| :--- | :--- | :--- | :--- | :--- |
| **[01 · 检索基础设施与路由](01-retrieval-infrastructure.md)** | 受控对照（Antigravity）：7+2 对比、耗时拆解、路由 A/B、Q1–Q4 | 工具路由、检索质量、端到端耗时与宿主截断上限 | Eager `Exa`（`maxCharacters: 3000`）将 `Q3` 从 `95.3s` 降至 `41.3s`，直链率 `100%`。**负结果**：懒加载 `github` MCP 查概览使 `T4` 从 `55.6s` 恶化至 `95.6s`。 | **保留**互补路由与 Eager Exa |
| **[02 · 主动触发与规则瘦身](02-active-triggering-and-pruning.md)** | 受控对照（Antigravity）：29 + 10 + 44 + 38 + 20 场 | 主动检索触发、决策翻转、规则继承与常驻指令瘦身 | 成对边界 `Arm B` 在 `T1` 翻转 `2/2`、误触发 `0%`（`67.6s` vs `80.6s`）；三规则瘦身降 `-20.9%` Token（`10/10`）。**负结果**：能力地图 `+43.2%` 耗时；Hook `1/2` 翻转；抽象 `E` 在 `G5` 退化至 `0/2`。 | **采用** `Arm B` 与精简三规则；**淘汰**能力地图与 Hook |
| **[03 · 自主认知扩展消融](03-cognitive-expansion-and-ablation.md)** | 受控消融（Antigravity）：15 框架调研 + 35 场消融 | 强制前置探索或纯内部推理何时对工程任务有益 | 基线 `Arm A` `7/7` 全过、均耗 `88.7s`、`40.4` 行。**负结果**：强制探索（`B`/`D`）增耗 `+47%/+56%`；纯内部 `E` 耗时 `2.5×` 并在 `T6` 写出 `1,296` 行 Win64 机器码。 | **保留** `Arm A`；不上强制前置检索 |
| **[04 · 领域知识盲区](04-domain-blind-spots.md)** | 受控对照（Antigravity）：24 场（3 组 × 8 题） | 发现盲区、查询框架锁定与浅层功能门禁 | 外部结构检索在 `D4`/`D8` 挖出时效签名与无障碍法规细节，但在 6 个主开放题与基线持平（`49/60`）；`S` 组在 `D1`/`D7` 仍困在程序化范式。 | **调整** `web-researcher`；不上常驻检查表 |
| **[05 · 目标表征与落地](05-goal-framing-and-implementation.md)** | 受控对照（Antigravity）：12 场核心 + 8 场追验（20 场） | 解法中立检索、新会话交接、预设注入与环境污染 | 目标优先两组 Stage 1 均得 `24/24`（基线 `0/24`）；新会话实施 `C` Stage 2 得 `29/32`（`B` 为 `23/32`），较 `A` 增耗 `+46.6%`；注入预设增耗 `+18.5%`、输入 `+32.1%`。 | **仅保留**高返工多范式任务的按需两段式交付 |
| **[06 · 研究向交付转化审查](06-research-to-delivery.md)** | 配对审查对照（Antigravity）：6 场 + 7 组定性复核 | 追踪“研究 → 决策 → 交付”与 Verification vs Validation | 审查均耗降 `-26.2%`（`84.3s → 62.2s`），清晰定位缺失接口（`F1-B`）与未接线清单字段（`F2-B`）。 | **合入** `independent-reviewer` 与 `engineering-review` |
| **[07 · 长程收敛试点与可靠性校准](07-long-horizon-reliability-and-convergence.md)** | 源码审计 + 暂停试点：6 开源仓 + 1 论文 + 暂停 `n=1` 试点 | 五层失效耦合体系与重型多角色编排 ROI | 触发 `route_switch` ≠ 目标收敛（`8/9`）；Critic 成本 `>2×`；沉淀五层失效模型与 5 项校准边界（`Anti-Windup` 明示为研究类比）。 | **如实归档**暂停边界；淘汰重型状态机 |
| **[08 · 问题认知、默认复用策略与循证裁剪](08-cognitive-calibration-and-evidence-based-pruning.md)** | 案例 + 探针 + 跨宿主实测：`-892` 行裁剪、`n=1` 探针、Claude/Codex 4 题 | 前提核验、复用优先默认策略与自研脚本循证裁剪 | 删 `anti_slop_gate.py` → `ruff`、删 `run_ledger.py` → `Git+pytest`（净删 `892` 行）；收缩 2 项有界薄胶水；Claude 4/4、Codex 4/4 实质通过。 | **升级**规则与子代理；开源 `tools/` 并加固评测 |

### 从目标理解到实际交付的四个断点（研究 04–06 综合）

| 认知链路 | 实测例子 | 现有缓解与边界 |
| :--- | :--- | :--- |
| **目标理解 → 查询构建** | 目标优先两组的研究阶段均得 `24/24`，基线四题均未检索；向独立研究者注入预设路径后，查询仍能保持解法中立，但耗时（`+18.5%`）及输入 Token（`+32.1%`）上升。 | 带上目标、输入输出、硬约束与验收条件，省略未核实草稿；仍依赖主代理识别是否需要研究。 |
| **查询构建 → 知识获取** | 领域实验中 `S` 组七个开放题都触发检索，但 Web Audio 与 WebGL 查询仍局限在程序化范式；六项主任务中 `S` 与 `A` 同为 `49/60`，但挖出了 `D4`/`D8` 时效事实。 | 并列调查成熟资源与资产、专业工具链与标准、自研实现，借用权威目录补维；仍受搜索范围与预算约束。 |
| **知识获取 → 工程决策** | 私有渲染案例早期用过外部材质库，随后评估未单列资产生态；`F1-B` 找到版面 OCR 方案，实施时未尝试安装便退回宿主 OCR。 | 在关键取舍处记录证据、适用条件与重审条件；有证据支持的降级仍合法，零尝试隐性退让则需拦截。 |
| **工程决策 → 实际交付** | `F2-B` 声明运行时加载契约但未接线；`F2-C` 声明的解码器缺失；`F4-C-Contam` 调研了 Worker 却未落地。 | 独立审查串联研究、设计、代码与验收证据，区分 Verification 与 Validation；浅层测试通过仍无法替代专业目标实测。 |

---

## 4. 复现与核查入口

| 核查级别 | 可核验内容 | 命令与入口 |
| :--- | :--- | :--- |
| **1. 离线确定性复算与合成样本** | 复算 `research/data/2026-12-05/` 全部 50 条记录、均值、相对成本与分数总计；复验 D5-A 单测与 F3/F4 样本 SHA-256。 | `python research/data/2026-12-05/recompute.py`<br/>详见 [2026-12-05 数据与复现说明](data/2026-12-05/README.md) |
| **2. 离线工具、适配层与评测判据单测** | 无需实时调用模型，离线验证 `security_gate.py`、`web_runtime_probe.py`、`review_receipts.py`、`audit_config.py` 及 `engineering-review` mutant/判据契约。 | `python -m unittest discover -s tools -v`<br/>`python -m unittest discover -s adapters/codex -v`<br/>`python -m unittest discover -s evals/engineering-review -v`<br/>`python -m unittest discover -s scripts/tests -v` |
| **3. 跨宿主提示词级行为评测** | 在空临时目录对 `claude`、`codex` 或 `agy` 运行 `EVAL-01`–`EVAL-04`（隔离工作区文件，继承用户宿主全局配置）。 | `python evals/engineering-review/run_eval.py --runner codex --target current --repeat 1` |
| **4. 宿主依赖的完整对照复现** | 完整重跑研究 01–06 需匹配宿主、模型族、干净临时配置与独立依赖环境。 | 协议与评分表：[v0.1 评分标准](data/rubrics-and-tasks.md) · [2026-12-05 宿主复现条件](data/2026-12-05/README.md#host-dependent-reruns) |
| **5. 历史案例溯源** | 私有渲染案例与脱敏结项记录仅支持按证据条目核查，不包含原始私有源码与硬件环境。 | [2026-12-05 证据与修正记录](data/2026-12-05/evidence.md) |

---

## 5. 累计运行口径、版本与纠错政策

### 累计运行口径

按[英文统一口径](README.md#counting-runs)，研究 01–06 累计记录 **226 条运行记录**（历史 176 场 + 后期 50 场：领域盲区 24 场、目标表征与落地 20 场、转化审查对照 6 场）。**这是跨 6 项不同协议的累计运行记账数，而非 226 个同口径独立有效样本**：多数实验单元样本量为 `n=1–2`，6 场审查对照复用了表征实验的 3 个产物，20 场表征记录中包含 4 次已标注剔除的环境污染重复运行；研究 07 的暂停 `n=1` 试点、研究 08 的 `n=1` 行为冒烟探针与跨宿主 4 题评测、安装检查、案例复核及评分修订单独报告。

### 可追溯性与纠错纪律

- **追补标注，不静默篡改历史**：复审发现样本缺陷、环境污染或评分修订时，原始数据行保留在 `research/data/` 中并通过显式标记与带日期的勘误记录说明（见 [`data/2026-12-05/evidence.md`](data/2026-12-05/evidence.md) 与 [`negative-results-and-limits.md`](negative-results-and-limits.md)）。
- **实验提示词与生产资产隔离**：历史实验增量文本留在 `research/data/` 归档；当前生产规则、Skill 与工具在 `instructions/`、`agents/`、`skills/` 与 `tools/` 独立版本化维护（变更追踪见 [`CHANGELOG.md`](../CHANGELOG.md) 与 [`docs/provenance-and-sanitization.md`](../docs/provenance-and-sanitization.md)）。
