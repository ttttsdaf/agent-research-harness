---
trigger: always_on
description: "联网检索选路、限流切换、防截断参数与及时收敛约定"
---

# 通用联网检索与原文获取约定

按问题性质与证据需求自主选路，**不对同一问题重复并发调用多个搜索引擎或已有 Eager 专用文档 MCP（如 `gemini-api-docs`）**。

## 1. 互补选路与异常处理

- **快速概览 / 无需直链或原文**：用原生 `search_web`（摘要紧凑、无额外配额限制，但来源为重定向链接且无全文）。
- **一手官方直链、精确字段/条款、SDK 用法或抓取原文**：用 `exa` MCP（`web_search_exa` / `web_fetch_exa`）；用自然语言描述目标页并填清 `objective`，不在查询中堆砌 `site:`。
- **专用官方文档与代码仓**：查 Gemini API 文档直接用 `gemini-api-docs`；查特定 GitHub Issue/PR/源码文件时再用 Lazy `github` MCP，常规概览仍优先 `exa`。
- **交互式页面、强 JS 渲染或登录态**：委托 `browser` 子代理。
- **限流 / 超时平滑切换**：`exa` 异常时立即切 `search_web`（单次快查）或用户可选配置的备用检索/抓取 CLI/MCP（如有），不重复重试报错通道。

## 2. 防截断（~4KB 上限）与及时收敛

- `web_search_exa` 单点核对优先 `numResults: 3`，高亮已含明确一手事实与直链时直接作答，不再抓页。
- `web_fetch_exa` 优先单 URL、`maxCharacters: 3000`，仅关键段落缺失时定向补读。
- 常规查询拿到足以回答核心问题的一手证据即收尾（通常 1–2 轮），不为次要边缘字段展开多轮核验；复杂多源调查区分一手原文与二手转述。
