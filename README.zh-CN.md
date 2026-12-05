# Agent Research Harness

[English README](README.md)

**面向 Antigravity 的实证检索增强配置、主动决策触发规则、专职子代理与对照消融研究合集。**

本仓库同时提供两部分内容：
1. **立即可用的 Antigravity 实战配置**：Exa MCP（Eager 模式 + 动态高亮）、3 份精简 `always_on` 规则、2 个只读专职子代理（**同时提供英文主版与脱敏中文实证版**），以及零依赖的 Python 配置自检脚本。
2. **配置取舍背后的实证证据**：累计收录 Antigravity 的 226 条对照研究运行记录，保留负面结果、冻结评分标准、脱敏数据与适用边界。[累计口径](research/README.md#counting-runs)

## v0.2.0 · 从目标到实际交付

新增领域盲区 24 场、目标表征与实施 20 场、审查对照 6 场。四个断点分别出现在目标转成查询、查询获取知识、知识进入决策和决策落实到交付时。主动检索仍可能被原范式锁定，好的研究和较差的实施可以同时出现，测试通过也可能遗漏真正的专业目标。本版同步两项按需调用的子代理改进。[研究概览](research/README.zh-CN.md) · [数据与复现](research/data/2026-12-05/README.md) · [版本记录](CHANGELOG.md)

---

## 核心实验结论摘要（含正/负收益结果）

> 下表为 v0.1 研究摘要。原始运行使用 Windows Antigravity 和简体中文规则。各阶段、模型及验证状态见[溯源与脱敏](docs/provenance-and-sanitization.md)和[负结果与局限](research/negative-results-and-limits.md)。

| 研究专题 | 实验规模 | 核心结论（含负结果 / 淘汰项） | 最终决策 |
| :--- | :--- | :--- | :--- |
| **[检索基础设施与路由](research/01-retrieval-infrastructure.md)** | 7+2 检索对比 + 耗时拆解 + A/B + 四类任务实测 | `Exa MCP`（`?dynamicHighlights=true`、`eager: true`）+ `trigger: always_on` + `maxCharacters: 3000`（防宿主 ~4KB 截断）将官方 API 核对耗时从 **95.3s 降至 41.3s**（`flash_lite` 实测 **4.0–4.9s**），直链率 **100%**。**负结果**：B1 曾把 GitHub 概览导向懒加载 `github` MCP，导致 T4 从 **55.6s 恶化至 95.6s**。 | **保留** B2 路由 + Eager Exa；懒加载 `github` MCP 仅用于查特定 Issue/PR/源码 |
| **[Phase 1 极简原则 vs 能力地图](research/02-active-triggering-and-pruning.md#1-phase-1-minimal-principle-vs-capability-map-29-valid-runs)** | 29 场有效隔离运行 | **负结果**：常驻能力地图（`Arm 1m+Map`）使 Stage 1 总耗时增加 **+43.2%**、未缓存输入 **+39.8%**、Skill 主动读取仍为 **0**，且造成 S2 表格表头退化。 | **淘汰**能力地图；保留极简原则增量 |
| **[主动检索触发对照](research/02-active-triggering-and-pruning.md#3-active-retrieval-triggering-ab-44-isolated-runs)** | 44 场（`Arm A/B/C/D`，冻结 T1–T7 判据） | 轻量语义关键边界（`Arm B`）在强诱导自研 T1 取得 **2/2** 触发 + **2/2** 决策翻转，T2/T7 误触发 **0%**，均耗低于基线（**67.6s** vs **80.6s**）。**负结果**：词法 `PreInvocation` Hook（`Arm D`）决策翻转较弱（`1/2`）且受限于宿主 fail-open 机制。 | **采用** `Arm B`；**放弃** `Arm D` Hook；`Arm C` 仅作按需深挖 |
| **[规则泛化 B vs 抽象原则 E](research/02-active-triggering-and-pruning.md#4-rule-generalization-ab-specific-boundaries-b-vs-abstract-principle-e-38-runs)** | 33 场 + 5 场无混淆复验（共 38 场） | 揭露子代理继承 `<user_rules>` 造成的实验混淆。**负结果**：物理替换为抽象原则 `E` 后，在强诱导自研 `G5` 退化至 **0/2**（`B` 累计 **4/4**）。 | **保留**成对具体边界 `B` |
| **[提示词体系瘦身](research/02-active-triggering-and-pruning.md#6-prompt-architecture-refactor--pruning-20-paired-runs)** | 20 场配对对照（`inherit` 模型） | 去重精简 4 份常驻规则后，全部常驻规则估算 Token 降 **-20.9%**（`6,172 -> 4,883`），首轮输入均值省 **-846.9 tokens/会话**，10/10 零退化。 | **采用**精简后的三规则结构 |
| **[自主认知扩展消融](research/03-cognitive-expansion-and-ablation.md)** | 35 场（5 组 × 7 类工程题） | 现行基线（`Arm A`）**7/7** 全过、均耗 **88.7s**、均代码 **40.4 行**。**负结果**：强制前置探索（`B`/`D`）无通过率优势却增耗 **+47% / +56%**，并在负对照 T5 误触发联网；纯内部组（`E`）耗时 **2.5×** 并在 T6 写出 **1,296 行 Win64 汇编**。 | **保留**基线 `Arm A`；不上线强制前置检索 |

---

## 5 分钟快速上手（仅限 Antigravity）

> 可安装配置面向 **Antigravity**（`~/.gemini/config/`）。其他宿主的行为需要独立验证。

1. **备份原配置**：先备份 `~/.gemini/config/mcp_config.json`、`rules/` 与 `agents/`。
2. **接入 Exa MCP**：将 [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json) 中的 `"exa"` 项合入 `~/.gemini/config/mcp_config.json`（**须保存为无 BOM 的 UTF-8**；填入在 [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys) 免费申请的 Key，或先去掉 `"headers"` 匿名试用约 50 次/天限额）。
3. **安装规则与子代理**（按需二选一）：
   - **英文发布版**：复制 `instructions/antigravity/*.md` 至 `~/.gemini/config/rules/`，复制 `agents/antigravity/*.md` 至 `~/.gemini/config/agents/`
   - **中文实证参考版**：复制 `instructions/antigravity.zh-CN/*.md` 至 `~/.gemini/config/rules/`，复制 `agents/antigravity.zh-CN/*.md` 至 `~/.gemini/config/agents/`
4. **运行只读配置自检**（Python 3.10+ 标准库，零外部依赖）：
   ```bash
   python scripts/audit_config.py
   ```
   确认末尾输出 `Summary: 0 errors, 0 warnings`。
5. **重启 Antigravity** 并在新会话中按 [docs/quickstart-antigravity.md](docs/quickstart-antigravity.md) 跑两条冒烟测试。

---

## 仓库导览

- **可安装配置与工具**：
  - [`configs/antigravity/mcp_config.example.json`](configs/antigravity/mcp_config.example.json)
  - 英文版：[`instructions/antigravity/`](instructions/antigravity/) · [`agents/antigravity/`](agents/antigravity/)
  - 中文实证参考版：[`instructions/antigravity.zh-CN/`](instructions/antigravity.zh-CN/) · [`agents/antigravity.zh-CN/`](agents/antigravity.zh-CN/)
  - 自检与上手：[`scripts/audit_config.py`](scripts/audit_config.py) · [快速开始（英文）](docs/quickstart-antigravity.md)
- **研究报告、判据与脱敏结构化数据（英文主版）**：
  - [01 · 检索基础设施与延迟诊断](research/01-retrieval-infrastructure.md)
  - [02 · 主动触发、规则泛化与瘦身](research/02-active-triggering-and-pruning.md)
  - [03 · 认知扩展调研与 35 场消融](research/03-cognitive-expansion-and-ablation.md)
  - [04 · 领域知识盲区](research/04-domain-blind-spots.md) · [05 · 目标表征与落地](research/05-goal-framing-and-implementation.md) · [06 · 转化审查](research/06-research-to-delivery.md)
  - [负结果、方法学陷阱与边界](research/negative-results-and-limits.md)
  - [脱敏任务、评分标准与结构化指标（`research/data/`）](research/data/rubrics-and-tasks.md)
  - [版本溯源与脱敏说明](docs/provenance-and-sanitization.md) · [按需研究与审查方法](docs/research-methods.md#中文方法)

---

## 边界声明与许可证

- **验证范围**：[溯源记录](docs/provenance-and-sanitization.md)区分 v0.1 实调、v0.2 配置复核及 50 条原始运行记录。实证结论仍有语言和宿主边界。
- **样本与实际目标**：新增研究使用单模型、小样本，部分重复运行存在已披露的环境污染。代码、评分表或样本测试无法独立证明视觉品质、无障碍、生产签名或浏览器性能。
- **许可证**：仓库自身代码与文档采用 **MIT** 协议（见 [LICENSE](LICENSE)）；引用的第三方论文、开源仓库与工具均保留其原始版权与许可证。
