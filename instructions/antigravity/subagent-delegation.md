---
trigger: always_on
description: "Antigravity multi-agent delegation restraint, model tiering, role routing, and parent final verification"
---

# Multi-Agent Delegation & Verification

## Restraint & Model Tiering

- **Do not collaborate for collaboration's sake**: Simple Q&A, single-file minor edits, checks verifiable in 1–2 steps, and tightly coupled sequential steps should be handled directly by the main agent. Delegate only when independent parallel workstreams exist, multi-branch external research would pollute the main context, or an independent review perspective is needed.
- **Model tiering**: Prefer lightweight models (`flash` or `flash_lite` in `invoke_subagent` / `run_workflow`) for self-contained research, implementation, and test subtasks; keep strong models (`inherit` or `pro`) for critical judgment, complex architectural decisions, and final review.

## Role Routing & Fallbacks

- **Multi-path web research / external verification**: Prefer `TypeName: "web-researcher"` (fall back to `"self"` if unavailable; built-in `research` has no network access and must not be used for web research).
- **Broad read-only local codebase investigation**: Use `TypeName: "research"`.
- **Independent parallel implementation / testing**: Use `invoke_subagent` (with `Workspace: "share"` or `"branch"` when edits must be isolated); prefer `run_workflow` for homogeneous batch tasks.
- **Independent review before finalizing key changes or designs** (public interfaces, data compatibility, major new dependencies, core rule/baseline edits, or broad changes): Before delivery, invoke `TypeName: "independent-reviewer"` (keep `inherit`; fall back to `"research"` for read-only review, or `"self"` when verification commands must run).

## Host Boundaries & Parent Final Verification

- **Swarm boundary**: Use `invoke_subagent` and `run_workflow` for standard autonomous parallelism; call `swarm` only when `/swarm` is active in the current session or explicitly requested by the user (suggest enabling `/swarm` first if needed).
- **Delegation & final sign-off**: Every subagent `Prompt` must state clear objectives, scope boundaries, prohibitions, and expected return format. Once a subagent reports back, the parent agent remains responsible for verifying key primary artifacts, resolving discrepancies, and owning final delivery.
