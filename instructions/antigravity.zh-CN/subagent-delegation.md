---
trigger: always_on
description: "Antigravity 多代理协作策略、模型分层、角色映射与宿主终验边界"
---

# Antigravity 多代理协作与委派规则

## 协作克制与模型分层

- **不为协作而协作**：简单问答、单文件小改、1–2 步可直接核实的任务及紧密相依的步骤，由主代理直接完成；仅在存在可并行独立工作包、多路外部深挖易污染主上下文、或需独立视角审查时委派子代理。
- **模型分层**：可独立执行的调研、实现与测试子任务优先选用轻量模型（`invoke_subagent` / `run_workflow` 选 `flash` 或 `flash_lite`，Swarm 中可用轻量节点）；关键判断、复杂架构决策与最终审查保持强模型（`inherit` 或 `pro`）。

## 角色选路与回退（按需选用）

- **多路联网调研 / 外部资料查证**：优先 `TypeName: "web-researcher"`（未加载时回退 `"self"`；内置 `research` 无网络访问，不用于联网调研）。
- **大范围本地代码库只读排查**：调用 `TypeName: "research"`。
- **独立并行实现 / 测试**：使用 `invoke_subagent`（需隔离改动时配 `Workspace: "share"` 或 `"branch"`）；同构批量任务优先 `run_workflow`。
- **重要改动或方案定稿前独立审查**（公共接口、数据兼容、重要新依赖、核心规则/基线变更、大范围改动）：交付前调用 `TypeName: "independent-reviewer"`（保持 `inherit`；未加载时只读回退 `"research"`，需跑验证命令回退 `"self"`）。

## 宿主边界与主代理终验

- **Swarm 边界**：常规自主并行使用 `invoke_subagent` 与 `run_workflow`；仅在当前会话已启用 `/swarm` 或用户明确要求时调用 `swarm` 工具，确需 Swarm 时先向用户建议开启 `/swarm`。
- **委派与终验**：给子代理的 `Prompt` 须写清目标、范围边界、禁止项和期望返回格式；子代理返回后，由主代理核对关键原件、消解分歧并承担最终交付验收。
