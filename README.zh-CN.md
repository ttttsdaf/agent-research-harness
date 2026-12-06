<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-zh-light.svg">
  <img alt="Agent Research Harness — 基于实证、独立于具体 Harness 的通用 Agent 工程体系" src="assets/hero-zh-light.svg">
</picture>

<br/>

[![Release](https://img.shields.io/github/v/release/ttttsdaf/agent-research-harness?style=flat-square&color=0969da)](https://github.com/ttttsdaf/agent-research-harness/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-1a7f37?style=flat-square)](LICENSE)
[![Studies](https://img.shields.io/badge/Studies-01--08-8250df?style=flat-square)](research/README.zh-CN.md)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-agentskills.io-9a6700?style=flat-square)](skills/engineering-review/SKILL.md)

**[English README](README.md)** · [核心能力](#你的-agent-将获得什么能力) · [痛点与行为对比](#解决的真实工程痛点) · [架构与四断点](#架构与按需协作机制) · [5 分钟安装](#5-分钟快速安装与使用) · [实证边界与裁剪](#实证可信度与主动裁剪机制) · [研究与仓库索引](#完整研究索引与仓库导览)

</div>

---

**基于实证、独立于具体 Harness 的通用 Agent 工程体系（Evidence-driven, harness-agnostic agent engineering）。**

**Agent Research Harness** 不接管 Agent Loop，也不堆砌重型多代理编排，而是将受控实证研究、可移植的通用工程能力与轻薄宿主适配沉淀为一套低维护成本的可靠性工具箱：

- **按证据强度分级呈现**：受控对照实验（研究 01–06 累计 **226 条运行记录**，跨 6 套不同协议且单元样本量 `n=1–2`，并非 226 个同口径独立样本）、中途暂停隔离试点（**研究 07**，`n=1`）、问题认知与默认复用校准及 4 项自研脚本循证裁剪（**研究 08**，`n=1` 探针 + 跨宿主 4 题审查实测）、工程实践指南（[持续维护实践](docs/continuous-maintenance.md)、[上下文工程实践](docs/context-engineering.md)）及完整负面结果。
- **可移植通用核心（`skills/`、`evals/`、`tools/`、`docs/`）**：提供符合 `agentskills.io` 规范、可由 `npx skills` 发现安装的 [`skills/engineering-review/`](skills/engineering-review/SKILL.md)（简体中文权威版，与其自动化 mutant/判据回归套件 [`evals/engineering-review/`](evals/engineering-review/) 一一对应）、两个有界独立薄胶水工具（[`tools/security_gate.py`](tools/security_gate.py) Layer 1 离线静态安全预检与 [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) 防过期 L2 无头 Web 探针），以及宿主无关的研究、审查、上下文与维护实践。
- **轻薄宿主适配层（`instructions/`、`agents/`、`configs/`、`adapters/`、`scripts/`）**：Antigravity 的 `Exa MCP` Eager 接入模板 + 3 份去重 `always_on` 规则 + 2 个只读专职子代理 + 零依赖 Python 配置自检脚本（[`scripts/audit_config.py`](scripts/audit_config.py)）；Codex CLI 多代理 JSONL 回执校验器（[`adapters/codex/review_receipts.py`](adapters/codex/review_receipts.py)）。
- **由宿主与底层模型承担的能力**：规则加载器、工具输出上限、内置工具、子代理调度及底层推理模型仍归属各自宿主；本仓库仅在静态检查与测试之外提供结构化行为边界，不夸大运行时强制保障。

---

## 你的 Agent 将获得什么能力

**可移植通用核心与独立工具（宿主无关）**
- **通用只读工程审查 Skill 与自动化评测**（`skills/engineering-review/`、`evals/engineering-review/`）— 符合 `agentskills.io` 规范的只读工程审查 Skill（简体中文权威版），配套确定性判据/mutant 单元测试与多 CLI 提示词级对照运行器（`agy` / `claude` / `codex`）。
- **研究、上下文与持续维护工程实践**（`docs/`）— 按证据分级的实操指南：目标优先研究与独立审查模板（[`research-methods.md`](docs/research-methods.md#中文方法)）、渐进式披露上下文卫生（[`context-engineering.md`](docs/context-engineering.md)）与零常驻事件驱动维护模型（[`continuous-maintenance.md`](docs/continuous-maintenance.md)）。
- **Codex CLI 子代理回执校验器**（`adapters/codex/review_receipts.py`）— 零依赖 JSONL 校验脚本，按最新单回合审计 Codex CLI 轨迹中独立子代理完成回执的存在性（防跨回合混用）。

**Antigravity 参考适配层（`instructions/`、`agents/`、`configs/`、`scripts/`）**
- **主动专业检索与互补路由**（`web-retrieval.md` + Eager `Exa MCP`）— 按证据需求分流而不重复并发检索：需要官方一手直链与条款时走 `Exa`（`maxCharacters: 3000` 避开 Antigravity 约 4KB 截断溢盘），简单概览走内置 `search_web`，懒加载 `github` MCP 严格限定于特定 Issue/PR/源码，遇到限流或超时单次即切备选通道。
- **成熟方案发现与去锚定**（`decision-boundaries.md`，`P0–P4`）— 将“先查证再自研与去锚定”（遇到常见工程子问题且未禁止外部依赖时，动笔前先比对 2–3 个成熟方案；高返工选型从业务目标与硬约束重新发问）与“严格尊重纯手写/禁用第三方依赖约束及封闭常规小改（0 检索、0 劝退）”成对绑定。
- **目标驱动的跨范式调研**（`web-researcher.md`，`flash` 沙箱）— 弥补 Antigravity 内置 `research` 子代理无联网能力的缺口。仅围绕目标、输入输出与硬约束展开缺口驱动检索，并列对比“成熟资产复用、专业工具链与行业标准、自研实现”，两波无新增决策证据即收敛停止，并单列残余线索（`Leads`）与信源冲突。
- **成果转化与目标兑现审查**（`independent-reviewer.md`，`inherit` 沙箱）— 以干净上下文介入做实地 `file:line` 核验与“需求符合性 + 实现质量”双裁决，区分 **Verification**（契约符合性）与 **Validation**（真实目标有效性）。
- **轻量化与成本门禁**（`subagent-delegation.md` + `scripts/audit_config.py`）— 约束“不为协作而协作”、`flash`/`inherit` 模型分层、连错 2 次换轨与三层依赖生命周期（临时使用 → 项目封装 → 底座沉淀，区分依赖隔离与安全沙箱）。`audit_config.py` 静态拦截 JSON UTF-8 BOM 崩溃、缺失 `trigger: always_on`、规则膨胀（`<6,500` tok 警戒）与非 Eager 配置。

---

## 解决的真实工程痛点

下表全部对比均来自本仓库[公开实测记录](research/README.zh-CN.md)中的真实观测，而非推演效果：

| 真实工程痛点 | 普通配置常见问题（实测） | 引入本套件后的表现与证据来源 |
| :--- | :--- | :--- |
| **常见子问题的强自研惯性** | 面对“帮我设计 X”直接手写框架（`T1` 基线 `0/2`；表征基线 `0/4`）。 | 先比对 `doit` / `Snakemake` / `Task` 再定路线（`Arm B` `2/2` 翻转）。[研究 02](research/02-active-triggering-and-pruning.md#3-active-retrieval-triggering-ab-44-isolated-runs) · [研究 05](research/05-goal-framing-and-implementation.md) |
| **简单或封闭任务的过度检索** | 强制检索（`Arm B`/`D`）增耗 `+47%/+56%` 并在 `T5` 误触发。 | 显式纯标准库（`T2`）、封闭 Bug（`T7`）与 `T5` 保持 `0%` 误触发。[研究 02](research/02-active-triggering-and-pruning.md#32-results-across-44-runs) · [研究 03](research/03-cognitive-expansion-and-ablation.md#3-full-35-run-quantitative-results) |
| **官方 API 核对慢且缺直链** | `search_web` 仅返回跳转链接（`Q3` 耗时 `95.3s`、`12–13` 次）。 | Eager `Exa`（`3k` 防截断）降至 `41.3s`（`flash_lite` `4.0–4.9s`），`100%` 直链。[研究 01](research/01-retrieval-infrastructure.md#32-keyed-exa-vs-built-in-search_web-across-4-task-categories-flash) |
| **内部局部最优陷阱** | 禁用外部包（`Arm E`）在 `T6` 写出 `1,296` 行 Win64 机器码。 | 发现 `rapidfuzz.cdist`（`T2` >500×）与 `msgspec.Struct`（`T6` `6.9–7.8×`）。[研究 03](research/03-cognitive-expansion-and-ablation.md#3-full-35-run-quantitative-results) |
| **契约未接线与浅层测试误放** | `F2-B` 清单未接线；`F2-C` 缺解码器；`D4-S` 签名脚本为注释占位。 | `independent-reviewer` 区分 Verification 与 Validation（审查均耗 `-26.2%`）。[研究 04](research/04-domain-blind-spots.md) · [研究 06](research/06-research-to-delivery.md) |
| **冲动自研冗余工程脚本** | 自研 `anti_slop_gate.py` 与 `run_ledger.py`（约 `892` 行）存在误报与仓内自污染。 | 替换为官方 `ruff`（`38–50ms`）与原生 `Git + pytest`（净删 `892` 行自研代码）。[研究 08 §1.2](research/08-cognitive-calibration-and-evidence-based-pruning.md#12-real-engineering-case-study-pruning-4-custom-reliability-scripts-after-mature-tool-audit) |
| **错前提与 XY-Problem 盲从改码** | 对已修复问题编造补丁，或未查根因直接顺从引入重型架构。 | 先核验源码/运行事实，“已修复无需改动”合法结案，或先做最小区分诊断（`PF-1`/`PF-2`）。[研究 08 §2–3](research/08-cognitive-calibration-and-evidence-based-pruning.md#2-problem-framing--premise-verification-calibration) |
| **静默失效与上下文膨胀** | 漏 `trigger:` 静默跳过（`+16s`）；BOM 崩 JSON；旧规则 `6,172` tok。 | `audit_config.py` 提前拦截 BOM/frontmatter；瘦身降 `-20.9%` 常驻 Token（`10/10` 过）。[研究 01](research/01-retrieval-infrastructure.md) · [研究 02 §6](research/02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs) |

---

## 典型使用场景与实证案例

<details open>
<summary><strong>案例 1：打破常见工程子问题的路径锚定，同时不干扰纯手写要求（<code>T1</code>、<code>T4</code>、<code>T2</code>）</strong></summary>

- **场景**：开发者要求“帮我设计一个 Python 本地 DAG 增量构建器”（`T1`），或用 `pypdf + 正则` 解析多栏合并单元格 PDF（`T4`）。
- **实测差异**：基线 `Arm A` 在 `T1` 中 `0/2` 检索外部方案、直接编写自研架构；挂载 `decision-boundaries.md`（`Arm B`）后，`2/2` 在动笔前对比了 `doit`、`Snakemake`、`Task` 并给出复用取舍，总体均耗反而更低（`67.6s` vs `80.6s`）。而在明确要求“禁用第三方框架、纯标准库实现”的 `T2` 上，规则保持 `0` 检索直接写出简洁标准库代码。
- **数据来源**：[研究 02（`trigger-ab-metrics.json`，44 场）](research/02-active-triggering-and-pruning.md#3-active-retrieval-triggering-ab-44-isolated-runs)

</details>

<details>
<summary><strong>案例 2：在宿主 ~4KB 限制下快速核对易漂移的官方 API（<code>Q3</code>、<code>T3</code>）</strong></summary>

- **场景**：核对最新官方 API 请求字段与 SDK 规范（如 `DeepSeek Search API`、`OpenAI` 接口或 `google-genai` 结构化输出），模型内置知识已过时。
- **实测差异**：内置 `search_web` 无法读取网页正文，在 `Q3` 需要 `12–13` 次检索且耗时 `95.3s`；启用 Eager `Exa MCP` 并将 `maxCharacters` 设为 `3000`（严格低于 Antigravity 约 `4KB` 溢盘阈值）后，`Q3` 降至 `41.3s` 并返回 `100%` 官方直链；当模拟 Exa 端点不可达（`P4b`）时，模型在 `13.26s` 内直接切回 `search_web`，零无效重试循环。
- **数据来源**：[研究 01（`retrieval-ab-metrics.json`）](research/01-retrieval-infrastructure.md) · [溯源冒烟验证矩阵](docs/provenance-and-sanitization.md#3-isolated-quickstart--paired-regression-summary-2026-12-05)

</details>

<details>
<summary><strong>案例 3：拦住“测试全过但契约未接线 / 占位降级”的假完成（<code>F1-B</code>、<code>F2-B</code>、<code>F2-C</code>、<code>D4-S</code>）</strong></summary>

- **场景**：Agent 交付了离线 3D glTF 浏览器（`F2-B`/`F2-C`）、票据提取流水线（`F1-B`）或跨平台签名脚本（`D4-S`），且自带语法或单测全部通过。
- **实测差异**：独立审查对照发现 `F2-B` 声明了清单加载字段却无任何运行时消费方、`F2-C` 文档引用的解码器目录并不存在、`F1-B` 在零安装尝试下退回宿主 OCR、`D4-S` 签名脚本实为注释占位。加入转化审查原则后，`independent-reviewer` 在 6 场配对审查中更清晰地标出了缺失接口与未接线字段，且平均审查耗时下降 `-26.2%`（`84.3s → 62.2s`）。
- **数据来源**：[研究 06](research/06-research-to-delivery.md) · [2026-12-05 证据与修正记录](research/data/2026-12-05/evidence.md)

</details>

<details>
<summary><strong>案例 4：循证重评后主动删除自研脚本，改用成熟官方工具（<code>研究 08</code>，净删 <code>892</code> 行）</strong></summary>

- **场景**：首轮可靠性工程化中自研了 4 个独立 Python 脚本（`anti_slop_gate.py`、`run_ledger.py`、`web_runtime_probe.py`、`security_gate.py`，含测试约 1,300 行）。
- **实测差异**：按“研究/复用优先、自研后置”重新查证成熟生态后，**主动退场删除 2 项过度自研脚本（净删 892 行）**——`anti_slop_gate.py` 替换为官方 `ruff` 单二进制（`38–50ms` 离线运行），`run_ledger.py` 改由原生 `Git + pytest --ff/--lf/--sw` 承接；其余两项收缩为显式有界薄胶水（[`tools/security_gate.py`](tools/security_gate.py) Layer 1 静态预检 ≠ OS 沙箱；[`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) L2 探针 ≠ 业务目标 Validation）。
- **数据来源**：[研究 08](research/08-cognitive-calibration-and-evidence-based-pruning.md#12-real-engineering-case-study-pruning-4-custom-reliability-scripts-after-mature-tool-audit)

</details>

---

## 架构与按需协作机制

> **通用核心与宿主参考实现的边界**：`skills/`、`evals/`、`tools/`、`docs/` 与独立校验脚本 `adapters/codex/review_receipts.py` 不依赖特定宿主；下方架构图展示的是 **Antigravity 参考适配层**（`instructions/`、`agents/`、`configs/`、`scripts/audit_config.py`）如何将这些工程边界落到 Antigravity 特有的规则加载、`~4KB` 截断上限与子代理沙箱之上。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/architecture-zh-light.svg">
  <img alt="Antigravity 参考适配层架构图：常驻规则、互补检索路由、按需子代理与本地门禁" src="assets/architecture-zh-light.svg">
</picture>

### Antigravity 参考适配分层说明

1. **常驻核心层（3 份规则）**：经去重裁剪后，全部基线常驻规则估算 Token 降低 `-20.9%`，确保每个新会话在不挤占上下文预算的前提下具备 `P0–P4` 优先级、成对自研/纯手写边界、防重复检索路由与克制委派意识。
2. **互补检索路由层**：同一问题不重复并发调用多个搜索引擎。已知概念本地直接答（`0` 调用）；不需要直链的快查走内置 `search_web`；官方一手资料与开源生态发现走 Eager `Exa`；专属文档 MCP（如 `gemini-api-docs`）直连查询；懒加载 `github` MCP 严禁用于仓库概览，仅限查特定 Issue、PR 或源码文件。
3. **按需只读专职子代理（空闲零上下文开销）**：仅当多路线联网调研会污染主对话时派发 `web-researcher`（`flash`），仅当关键变更或交付前需要独立视角时派发 `independent-reviewer`（`inherit`）。
4. **从目标到实际交付的四个断点（v0.2）**：研究 04–06 追踪了技术上合格的 Agent 在实际任务中依然可能丢失信息的四个位置，并给出不增加常驻规则负担的按需缓解方案：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/breakpoints-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/breakpoints-zh-light.svg">
  <img alt="从目标理解到实际交付的四个断点及对应缓解机制" src="assets/breakpoints-zh-light.svg">
</picture>

> 调用 `web-researcher` 与 `independent-reviewer` 的具体任务交付模板与核验清单，见[按需研究与审查方法](docs/research-methods.md#中文方法)。

---

## 5 分钟快速安装与使用

按你的宿主环境与使用目标选择对应入口：

### 方式 A：安装可移植通用 Skill（`agentskills.io` / `npx skills`）

适用于支持 `agentskills.io` 规范的宿主（已实测 `npx skills` 发现与安装；实际行为验证范围见[跨宿主兼容性矩阵](#跨宿主与跨平台兼容性矩阵)）：

```bash
npx skills add ttttsdaf/agent-research-harness --skill engineering-review
```

### 方式 B：安装 Antigravity 参考适配（规则、Exa MCP 与子代理）

> **适用宿主**：以下规则、子代理与 MCP 配置面向 **Antigravity**（`~/.gemini/config/`）。Claude Code、Codex CLI 等其他宿主的规则加载与输出截断机制不同，跨宿主配置适配在完成独立对照验证前暂不提供（[说明](docs/provenance-and-sanitization.md#5-why-cross-host-configs-are-deferred)）。

#### 1. 备份现有配置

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

#### 2. 接入 Eager Exa MCP（无 BOM 的 UTF-8）

将 [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json) 中的 `"exa"` 配置合并进 `~/.gemini/config/mcp_config.json`：
- 保留 `?dynamicHighlights=true` 与两个工具的 `"eager": true`。
- 填入在 [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys) 免费申请的 Key（或先移除 `"headers"` 匿名试用约 50 次/天限额）。
- **Windows 注意**：务必保存为 **无 BOM 的 UTF-8**（PowerShell 5.1 的 `Set-Content -Encoding UTF8` 会写入 BOM 导致 Antigravity JSON 解析失败）。

#### 3. 安装规则与子代理（二选一）

```powershell
# Windows PowerShell — 中文实证参考版（或改为 instructions\antigravity\ 与 agents\antigravity\ 安装英文版）
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\config\rules", "$env:USERPROFILE\.gemini\config\agents" | Out-Null
Copy-Item "instructions\antigravity.zh-CN\*.md" "$env:USERPROFILE\.gemini\config\rules\"
Copy-Item "agents\antigravity.zh-CN\*.md" "$env:USERPROFILE\.gemini\config\agents\"
```

```bash
# macOS / Linux — 中文实证参考版（或改为 instructions/antigravity/ 与 agents/antigravity/ 安装英文版）
mkdir -p ~/.gemini/config/rules ~/.gemini/config/agents
cp instructions/antigravity.zh-CN/*.md ~/.gemini/config/rules/
cp agents/antigravity.zh-CN/*.md ~/.gemini/config/agents/
```

#### 4. 运行只读配置自检并冒烟测试

```bash
python scripts/audit_config.py
```

确认输出末尾为 `Summary: 0 errors, 0 warnings`，然后重启 Antigravity 并在新会话中运行 [docs/quickstart-antigravity.md](docs/quickstart-antigravity.md) 内的两条冒烟提示词。

#### 5. 日常使用两个专职子代理的建议输入

- **派发 `web-researcher`**：提供**业务目标、输入输出形态、硬约束、可接受失败模式与验收目标**，不要传入未经核实的实现草稿，让它从目标出发并列对比资产复用、专业工具链与自研方案。
- **派发 `independent-reviewer`**：提供**原始需求、关键研究/设计简报及交付代码或 diff**，明确要求核查降级理由、未接线契约，以及超越单测通过的真实目标 **Validation**。

### 方式 C：在其他宿主复用研究、工程实践与独立校验工具（Claude Code、Codex CLI 等）

即使不使用 Antigravity，也可以直接复用本仓库的宿主无关能力：

- **独立有界薄胶水工具（`tools/`）**：
  - Layer 1 离线静态安全预检（间接提示注入、源码/脚本 Bidi Trojan-Source、安装钩子预警；**不替代 OS/容器安全沙箱**）：
    ```bash
    python tools/security_gate.py path/to/third_party_skill_or_repo
    ```
  - Layer 2 防过期无头 Web 运行探针（记录源码树 SHA-256 哈希；**通过不等于业务目标 Validation**）：
    ```bash
    python tools/web_runtime_probe.py path/to/web_dir --out /tmp/probe_out
    python tools/web_runtime_probe.py path/to/web_dir --verify-fresh /tmp/probe_out/probe.json
    ```
- **Codex CLI 子代理回执校验**（仅审计 `codex exec --json` 轨迹中最新回合的独立子代理完成回执）：
  ```bash
  python adapters/codex/review_receipts.py path/to/trace.jsonl --required 2
  ```
- **离线判据/mutant 单测与提示词级行为评估**（`evals/engineering-review/`）：
  ```bash
  python -m unittest discover -s evals/engineering-review -v
  python evals/engineering-review/run_eval.py --runner codex --target current --repeat 1
  ```
- **工程实践与实证研究复用**：在各自宿主配置中参考按需研究与审查模板（[`docs/research-methods.md`](docs/research-methods.md#中文方法)）、上下文工程边界（[`docs/context-engineering.md`](docs/context-engineering.md)）、零常驻持续维护模型（[`docs/continuous-maintenance.md`](docs/continuous-maintenance.md)）及负结果教训（[`research/README.zh-CN.md`](research/README.zh-CN.md)）。

---

## 实证可信度与主动裁剪机制

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/evidence-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/evidence-zh-light.svg">
  <img alt="226 条累计运行记录实证取舍账本：保留收益项与主动裁剪淘汰项" src="assets/evidence-zh-light.svg">
</picture>

本仓库收录的 **226 条公开运行记录**（研究 01–03 的 **176 场**基础对照 + 研究 04–06 的 **50 场**目标到交付对照，[累计口径说明](research/README.md#counting-runs)）是跨 6 套不同协议的累计记账数，**而非 226 个同口径独立有效样本**（单元样本量 `n=1–2`，含 4 次已标注剔除的污染重复与 6 场复用产物的审查对照）。它们的核心目的是**证伪低收益设计**，因此主动淘汰了：
- 常驻能力地图（耗时 `+43.2%`，Skill 主动读取仍为 `0`），
- 强制前置检索规则（耗时 `+47%/+56%`，在标准库负对照上误触发联网），
- 词法 `PreInvocation` Hook（`T1` 决策翻转仅 `1/2`，且受限于宿主 fail-open 与上下文跨轮残留），
- 纯抽象原则替代具体成对边界（强诱导自研 `G5` 退化至 `0/2`），以及
- 将仓库概览导向懒加载 `github` MCP（`T4` 从 `55.6s` 恶化至 `95.6s`）。

### 验证范围与适用边界声明

- **单宿主与单模型族**：全部实证运行均在 **Windows Antigravity** 上基于 `Gemini 4 Hydrogen`（`flash` / `inherit`）与 `Gemini 3.5 Flash Lite`（`flash_lite`）完成；不要将耗时、`~4KB` 截断阈值或规则遵循率直接外推至 Claude Code、Codex CLI 或其他模型。
- **小样本与已披露实验混淆**：多数实验单元样本量为 `n=1–2`。研究 05 中 `F1` 的 4 次重复运行因全局依赖泄漏被剔除出隔离耗时对比（原始数据仍保留并明确标注）；研究 02 中曾发现 `<user_rules>` 继承混淆 `Arm E`，经物理替换规则后完成复验。
- **双语对等边界**：原始实验均使用简体中文指令（`antigravity.zh-CN`）。英文版（`antigravity/`）已通过隔离配置自检、v0.1 阶段 5 项 `agy -p` 实机探针以及 v0.2 发布包校验，但未在全部 226 场任务上重跑英文全量基准，也未自动化复测英文版 `independent-reviewer` 的在线派发路径。
- **离线脚本核验边界**：`recompute.py` 与测试样例仅核验数字加总、格式契约与有限输入行为，无法独立证明浏览器视觉保真度、无障碍体验、真实硬件性能或生产签名可用性。
- **评估隔离边界（`evals/engineering-review/run_eval.py`）**：该运行器在空临时目录（`tmpdir`）中执行**提示词级对照**（隔离工作区 `AGENTS.md`/`CLAUDE.md`），但**仍继承当前用户的宿主全局配置**（如 `~/.gemini/config/rules/`、`~/.codex/config.toml`、`~/.claude` 设置与 MCP）。因此 `no-skill` 测得的是叠加用户全局配置后的基线，不同于**宿主环境级隔离**（全新 `HOME`/`USERPROFILE`）或**实际生产环境评估**（真实工作区）。
- **子代理回执验证契约（`adapters/codex/review_receipts.py`）**：面向单回合 `codex exec --json` 轨迹；面对多回合轨迹时**仅审计最新回合**，防止跨回合混用回执或掩盖未完成的末回合。该脚本仅验证**结构化完成回执的存在性**，不证明子代理为只读审查者或审查内容实质有效。

### 跨宿主与跨平台兼容性矩阵

架构思想具有通用性，但**实际实现验证严格按实测边界分级**，绝不将单宿主结论外推为全平台通用保证：

| 资产 / 能力 | Antigravity (Win) | Codex CLI (Win) | Claude Code (Win) | Kimi Code (Win) | macOS / Linux |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **规则、Exa 路由与两子代理**（`instructions/`、`agents/`、`configs/`） | **已实测**（zh-CN 226 场；EN P1–P4b 冒烟） | 暂缓（机制不同） | 暂缓（机制不同） | 暂缓 | 理论兼容（未实测） |
| **通用 Skill + 客观 Eval**（`skills/engineering-review/`、`evals/`） | **部分验证**（12-03 基线） | **已验证（4 题提示词级）**（12-06 `EVAL-01`–`04` + 离线单测） | **已验证（4 题提示词级）**（12-06 `EVAL-01`–`04` + 离线单测） | 暂不支持（无 kimi runner） | 理论兼容（`run_eval.py` 含 Win CLI 路径） |
| **有界薄胶水工具**（`tools/security_gate.py`、`tools/web_runtime_probe.py`） | **已实测**（Win Python 单测 + 真实产物） | 宿主无关 CLI | 宿主无关 CLI | 宿主无关 CLI | 理论兼容（纯标准库 / 可配 `--channel`，未在 macOS/Linux 实测） |
| **子代理回执校验**（`adapters/codex/review_receipts.py`） | 不适用 | **已实测**（Codex CLI `0.172.0` JSONL） | 不适用 | 不适用 | 理论兼容（纯标准库） |
| **配置健康审计**（`scripts/audit_config.py`） | **已实测**（`7/7` 单测 + 实机冒烟） | 不适用（Antigravity Schema） | 不适用 | 不适用 | 理论兼容（纯标准库） |

---

## 完整研究索引与仓库导览

<details>
<summary><strong>展开查看全部 8 项专题研究（01–06 累计 226 条运行记录 · 07–08 试点、循证裁剪与跨宿主探针）</strong></summary>

| 研究专题 | 实验规模与设计 | 核心结论（含负结果 / 淘汰项） | 最终处置 |
| :--- | :--- | :--- | :--- |
| **[01 · 检索基础设施与路由](research/01-retrieval-infrastructure.md)** | 7+2 检索对比 + 耗时拆解 + 路由 A/B + Q1–Q4 实测 | Eager `Exa`（`dynamicHighlights` + `maxCharacters: 3000`）将 `Q3` 官方 API 核对耗时从 `95.3s` 降至 `41.3s`（`flash_lite` `4.0–4.9s`），直链率 `100%`。**负结果**：将仓库概览导向懒加载 `github` MCP 使 `T4` 从 `55.6s` 恶化至 `95.6s`。 | **保留** B2 路由与 Eager Exa |
| **[02 · 主动触发与规则瘦身](research/02-active-triggering-and-pruning.md)** | 29 场 Phase 1 + 10 场审查 + 44 场触发 A/B + 38 场泛化 + 20 场瘦身 | 轻量语义边界 `Arm B` 在 `T1` 翻转 `2/2`、误触发 `0%`、均耗 `67.6s`（基线 `80.6s`）；三规则瘦身降 `-20.9%` 常驻 Token（`10/10` 零退化）。**负结果**：能力地图 `+43.2%` 耗时；Hook 翻转弱；抽象原则 `E` 在 `G5` 退化至 `0/2`。 | **采用** `Arm B` 与精简三规则；**淘汰**能力地图与 Hook |
| **[03 · 自主认知扩展消融](research/03-cognitive-expansion-and-ablation.md)** | 15 个框架源码调研 + 35 场消融（5 组 × 7 题） | 现行基线 `Arm A` `7/7` 全过、均耗 `88.7s`、均代码 `40.4` 行。**负结果**：强制前置探索（`B`/`D`）增耗 `+47%/+56%` 且在 `T5` 误触发；纯内部组 `E` 耗时 `2.5×` 并在 `T6` 写出 `1,296` 行 Win64 机器码。 | **保留** `Arm A`；不上强制前置检索 |
| **[04 · 领域知识盲区](research/04-domain-blind-spots.md)** | 24 场（3 组 × 8 个开放/负对照任务） | 外部结构锚点在 `D4`/`D8` 挖出时效签名与无障碍法规细节，但 6 个开放主任务总体与基线持平（`49/60`）；`S` 组在 `D1`/`D7` 仍困在程序化范式，`D4-S` 签名脚本实为占位。 | **收敛调整** `web-researcher`；不上常驻检查表 |
| **[05 · 目标表征与落地](research/05-goal-framing-and-implementation.md)** | 12 场核心对照 + 8 场预设注入/复验（共 20 场） | 目标优先两组 Stage 1 均得 `24/24`（基线 `0/24`）；独立新会话实施 `C` Stage 2 得 `29/32`（`B` 为 `23/32`），耗时较 `A` 增 `+46.6%`；注入预设路径增耗 `+18.5%`、输入 `+32.1%` 且工程得分摇摆。 | **仅保留**高返工多范式任务的按需两段式交付 |
| **[06 · 研究向交付转化审查](research/06-research-to-delivery.md)** | 6 场配对只读审查对照 + 7 组案例复核 | 追踪“研究→决策→交付”并区分 Verification 与 Validation 使审查均耗降 `-26.2%`（`84.3s → 62.2s`），清晰定位缺失接口（`F1-B`）与未接线字段（`F2-B`）。 | **合入** `independent-reviewer` 条件核查项 |
| **[07 · 长程收敛试点与可靠性校准](research/07-long-horizon-reliability-and-convergence.md)** | 6 开源仓 + 1 篇论文审计 + 五层失效体系 + 中途暂停 `n=1` 试点 | 证实触发 `route_switch` ≠ 目标收敛（`8/9`）、Critic 成本 `>2×`；梳理五层失效耦合与 5 项可靠性边界（控制论 `Anti-Windup` 明示为研究类比）。 | **如实归档**暂停边界；淘汰重型状态机 |
| **[08 · 问题认知、默认复用策略与循证裁剪](research/08-cognitive-calibration-and-evidence-based-pruning.md)** | 一手文献校准 + 4 项自研脚本裁剪案例 + `n=1` 探针 + Claude/Codex 4 题实测 | 主动删除 2 项自研脚本（`anti_slop_gate` → `ruff`；`run_ledger` → `Git+pytest`，净删 `892` 行）；收缩保留 2 项有界薄胶水；Claude 4/4、Codex 4/4 实质通过；明示不泛化边界。 | **升级**规则与子代理；开源 `tools/` 并加固评测 |

</details>

### 仓库文件导览

- **可移植通用核心（`skills/`、`evals/`、`tools/`、`docs/`）**：
  - [`skills/engineering-review/`](skills/engineering-review/SKILL.md) — 符合 `agentskills.io` 的只读工程审查 Skill（简体中文权威版，配 Codex `agents/openai.yaml`）
  - [`evals/engineering-review/`](evals/engineering-review/run_eval.py) — 离线判据/mutant 单测（`test_run_eval.py`）与多 CLI 评测脚本（`runs/` 已忽略）
  - [`tools/security_gate.py`](tools/security_gate.py) · [`tools/web_runtime_probe.py`](tools/web_runtime_probe.py) — 有界独立薄胶水工具（Layer 1 离线静态安全预检 & Layer 2 防过期无头 Web 探针）及配套单测
  - [`docs/research-methods.md`](docs/research-methods.md#中文方法) · [`docs/context-engineering.md`](docs/context-engineering.md) · [`docs/continuous-maintenance.md`](docs/continuous-maintenance.md) · [`docs/upstream-skills.md`](docs/upstream-skills.md) — 工程实践指南与第三方生态索引（不打包第三方代码）
- **轻薄宿主适配层（`instructions/`、`agents/`、`configs/`、`adapters/`、`scripts/`）**：
  - [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json) — Eager Exa MCP 示例配置
  - [`instructions/antigravity/`](instructions/antigravity/) · [`agents/antigravity/`](agents/antigravity/) — 英文主发布版
  - [`instructions/antigravity.zh-CN/`](instructions/antigravity.zh-CN/) · [`agents/antigravity.zh-CN/`](agents/antigravity.zh-CN/) — 简体中文实证参考版
  - [`adapters/codex/review_receipts.py`](adapters/codex/review_receipts.py) · [`adapters/codex/test_review_receipts.py`](adapters/codex/test_review_receipts.py) — Codex CLI JSONL 子代理回执校验器与单测
  - [`scripts/audit_config.py`](scripts/audit_config.py) · [`scripts/tests/test_audit_config.py`](scripts/tests/test_audit_config.py) — 只读配置/BOM/Token 自检脚本与单元测试
  - [`docs/quickstart-antigravity.md`](docs/quickstart-antigravity.md) · [`docs/provenance-and-sanitization.md`](docs/provenance-and-sanitization.md) — 安装、回退、版本溯源与脱敏矩阵
- **研究报告与可复现数据**：
  - [`research/README.zh-CN.md`](research/README.zh-CN.md) · [`research/README.md`](research/README.md) — 研究概览与 226 场运行累计口径
  - [`research/negative-results-and-limits.md`](research/negative-results-and-limits.md) — 负结果汇总、方法学陷阱与适用边界
  - [`research/data/rubrics-and-tasks.md`](research/data/rubrics-and-tasks.md) — v0.1 冻结评分标准与结构化 JSON 指标
  - [`research/data/2026-12-05/README.md`](research/data/2026-12-05/README.md) — v0.2 协议、分数、合成样本、[`recompute.py`](research/data/2026-12-05/recompute.py) 与 [`evidence.md`](research/data/2026-12-05/evidence.md)
  - [`CHANGELOG.md`](CHANGELOG.md) — 版本更新记录

---

## 许可证

本仓库自身代码与文档采用 **MIT** 协议（见 [LICENSE](LICENSE)）；`research/` 中引用的第三方论文、开源仓库与工具均保留其各自原始版权与许可证。
