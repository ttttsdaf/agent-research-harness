# Context Engineering & Cross-Session Continuity

> **Evidence Tier**: **Synthesis of Controlled Local Studies (Studies 02, 05, 06), Local Failure Postmortems, and Primary External Literature (Anthropic, OpenAI, Factory.ai, Manus, Cognition, Vercel, ETH Zurich 2025–2026)**.

---

## 1. Context Layering: What Stays Always-On vs. On-Demand

| Layer | What Belongs Here | What Must Stay Out |
| :--- | :--- | :--- |
| **Always-On Core** (`<6,500` tok budget) | Priority hierarchy (`P0–P4`), paired guardrails (negative constraints + positive escape hatches), retrieval routing, delegation restraint, and concise navigation pointers. | Auto-generated repo trees, capability catalogs (`+43.2%` latency in Study 02), lint/style rules enforceable by tools, low-frequency workflows. |
| **On-Demand Skills & References** | Multi-step domain workflows (`skills/<name>/SKILL.md` following `agentskills.io` progressive disclosure) and deep reference tables (`references/`). | Hardcoded personal workspace paths or assumptions about repo-level scripts outside the skill folder. |
| **Project State Artifacts (Disk SSOT)** | Single primary entry README with a **3–5 line block** of *current status, verified assets/routes, and rejected routes*; Git diff/status; deterministic test outputs. | Duplicated status tables copied across multiple root/subproject files (guaranteed to drift). |
| **Isolated Subagent Contexts** | Goal, I/O contract, hard constraints, explicit file paths from repo root, and acceptance criteria—**without** unverified implementation presets (`+18.5%` latency / `+32.1%` input tokens when contaminated in Study 05). | Full parent conversation transcripts or raw multi-page web dumps (write bulky artifacts to disk and return 1k–2k token summaries + path pointers). |

---

## 2. Compaction vs. Context Reset (When to Start a Clean Session)

External production benchmarks (Factory.ai, 36,611 messages) show that **Artifact Trail** (which files were read/modified) is the weakest dimension across all LLM compaction methods (`2.19–2.45 / 5.0`), and our Study 05 showed that even strong models can degrade when transitioning directly from heavy exploration into coding inside the same polluted context (`Arm B` `23/32` vs. clean-context `Arm C` `29/32`).

- **Use in-session Compaction** when tight conversational back-and-forth matters and recent context is clean.
- **Prefer Context Reset (fresh session + disk artifacts)** at three high-leverage boundaries:
  1. **After heavy multi-paradigm research, before implementation** (when rework cost is high, balancing the `+22%–47%` extra budget of two-stage handoff);
  2. **After 2–3 stalled fix rounds** (preventing *Contextual Drag* where feeding failed attempts back into context drops accuracy `10–20%`, instead of looping on in-context self-reflection);
  3. **After repeated compactions** when drift, broken links, or forgotten rejected routes begin appearing.
- **Always pair Reset with deterministic ground truth**: read the 3–5 line project truth block + run `git status`/`git diff` (and native `pytest --ff` / `--lf --lfnf=none`) instead of trusting prose summaries of modified files or building custom ledger scripts. Treat *"premise contradicted / already fixed; no code change needed"* as a valid closeout to avoid forced edits.

---

## 3. Host-Agnostic Discovery vs. Custom SessionStart Hooks

For public, cross-host projects, **do not ship custom `SessionStart` hooks that inject bespoke CLI syntax**. Custom hooks break across hosts (different schemas in Claude Code, Codex, and Antigravity), trigger hash re-trust prompts, or risk double-injecting `AGENTS.md`.

Instead, use the portable baseline supported across modern coding agents:
1. A concise root `AGENTS.md` map (`~100–200` lines, guardrails + truth-source paths);
2. Standard `skills/<name>/SKILL.md` directories (`agentskills.io`) for on-demand workflows;
3. Native filesystem tools (`rg`/`glob`/targeted file reads) over local vector databases, knowledge graphs, or background memory daemons.

---

## 4. Known Host Boundaries (Do Not Fight Uncontrollable Host Overhead with Prompt Tricks)

Some context overhead originates inside desktop clients (e.g., always-loaded MCP schemas or shadow-mode skill catalogs) and cannot be eliminated by rewriting user rules. Measure first, optimize what is actually controllable (e.g., CLI tool-search flags, explicit `allow_implicit_invocation: false` for rarely used skills), and document uncontrollable host limits honestly.
