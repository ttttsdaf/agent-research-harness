# Negative Results, Methodological Traps & Limitations

A core goal of this repository is documenting **what did not work or was actively discarded**, alongside exact failure modes and non-extrapolation boundaries.

## 2026-12-05 follow-up

- Selective external structure searches improved timely evidence on D4/D8, but matched the baseline at 49/60 on the six main open tasks. Internal self-check scored 46/60. D6 triggered search in every arm and D5 stayed at zero. [Domain findings](04-domain-blind-spots.md)
- Goal-first research alone did not guarantee improved implementation. The two-stage condition cost more, and context cleanliness and extra compute changed alongside isolation. Preset injection increased costs and produced mixed downstream results. Host dependency leakage invalidated the isolated timing comparison for the four F1 repeats. [Framing findings](05-goal-framing-and-implementation.md)
- Verification has different strength across tasks. Syntax, fixture and contract checks did not establish browser visual fidelity, production signing, screen-reader quality or full-scale interaction latency. Review preserved a sensible downgrade in the three-case comparison. A reviewer can still miss an undocumented and untried way to satisfy a constraint. [Conversion findings](06-research-to-delivery.md)

---

## 1. Consolidated Negative & Null Results

| Candidate / Idea | Study | Observed Outcome | Reason Discarded / Deferred |
| :--- | :--- | :--- | :--- |
| **Always-on capability map** (`Arm 1m+Map`) | Phase 1 (29 runs) | Latency **+43.2%**, uncached input **+39.8%**, **0** skill reads, S2 table-header regression | Increases token tax and distraction without triggering skill usage |
| **Route GitHub overviews to lazy `github` MCP** (`B1`) | Retrieval A/B | T4 latency regressed **`55.6s -> 95.6s`** (5 schema reads + 20 API calls) | Lazy multi-tool MCP exploration explodes turns; keep general overviews on Eager `exa` |
| **`Parallel MCP` as always-on search** | Retrieval Infra | 7 tools exposed, ~6,900–10,100 tokens/search (2–3× Exa) | Unnecessary always-on tool surface & token bloat for routine lookups |
| **Lexical/rule `PreInvocation` Hook trigger** (`Arm D`) | Trigger A/B (44 runs) | Triggered `2/2` on T1, but only **`1/2`** flipped final decision (wrote DIY outline anyway) | Weaker decision flip than Arm B; host hooks fail-open, `PreInvocation` injects persist across turns, brittle lexical matching |
| **Replace specific boundary `B` with abstract principle `E`** | Rule Gen (38 runs) | Matched B on risk-conflict tasks (`G1`/`G4`), but collapsed **`0/2`** on DIY-framed `G5` (vs B `4/4`) | Under strong DIY framing, model compliance (`P1`) overrides abstract principles unless paired boundaries are explicit |
| **Non-prompt adaptive RAG classifiers** (`SAC`, `AdaRAGUE`, `External_Adaptive_Retrieval`) | Non-Prompt Survey | Empty placeholder repo / whitebox `logprobs` dependency / English Wiki entity binding | Factual QA uncertainty != coding agent overconfidence; incompatible with closed Antigravity host |
| **Global execution-loop increment** (`Module A`, ~280 tok) | Decision Autonomy (10 runs) | Baseline already `100%` on `C1`/`C3`/`C4`; minor improvement on `C5` | Insufficient net gain to justify permanent ~280-token rule tax |
| **Mandatory pre-coding external exploration** (`Arm B` / `Arm D` in Cognitive Expansion) | Cognitive Expansion (35 runs) | **7/7** pass (same as baseline), but latency **+47% / +56%**, output tokens **+57% / +72%**, 2–3 false searches on T5 | High cost overhead on routine/prior-covered tasks; reserve for high-rework or zero-memory domains |
| **Goal-capability gap trigger as default** (`Arm C`) | Cognitive Expansion (35 runs) | Lowest latency (`64.7s`), 0 false triggers, but **`res=0`** on non-quantified `T3`/`T7` & missed `cdist` on `T2` | Fails silently whenever an internal idea feels "good enough" or targets lack hard numbers |
| **Pure internal reasoning baseline** (`Arm E`, no web/pip) | Cognitive Expansion (35 runs) | Latency **2.5×**, tokens **3.6×**, LOC **7.4×** (wrote **1,296 lines of Win64 x86-64 machine code** on T6) | Quantifies the steep engineering & safety cost of denying external ecosystem access |
| **Stateful multi-role harnesses & heavy Critic loops** (`Arm C`/`D` + 6-repo audit) | Study 07 (paused `n=1` pilot + 6-repo audit) | Critic cost **`>2×`** (`425k+` tok on Task 1); firing `route_switch` did not guarantee convergence (`8/9`); upstream audits showed high-ceremony planning `-33 pt` | Rejected stateful multi-role DAG harnesses; prefer deterministic runtime probes + capped clean-context review |
| **Custom reliability scripts (`anti_slop_gate.py`, `run_ledger.py`)** | Study 08 (pruning case study) | ~892 LOC custom code with false-positive risk (`Goldziher/poly#24` 80–100% FP) & repo self-pollution | Deleted outright (`-892` LOC net); replaced with official `ruff` (`38–50 ms`) & native `Git + pytest` |
| **Four problem-framing anti-patterns** (generic humility, 8-step ACH tables, rigid reproduce-first, in-context failed-attempt reflection) | Study 08 (primary literature calibration) | `TPR-Bench` 9–10% correction; forced hedging `-6.0` to `-6.9 pp`; ACH zero accuracy gain; `FIXEDBENCH` excessive abstention; *Contextual Drag* `-10` to `-20%` | Replaced with source/runtime premise verification, 2–3 competing hypotheses + minimal diagnostic, VoI gating, and clean-context reset |

---

## 2. Methodological Traps & Discarded Runs Audit

Keeping an honest record of measurement pitfalls discovered during these studies:

1. **Silent rule non-loading (`trigger: always_on`)**: A rule file placed in `~/.gemini/config/rules/` without `trigger: always_on` YAML frontmatter was silently ignored by Antigravity, inflating baseline search latency by +16s before we noticed.
2. **Host `<user_rules>` inheritance confounding**: Antigravity subagents inherit active global `<user_rules>`. During Phase 1 of the Rule Generalization study, leaving Rule `B` mounted globally gave control Arms `A` and `E` an artificial lift (`res=1, 3` on `G5`), masking `E`'s true `0/2` failure until `B` was physically swapped out.
3. **Host truncation threshold misestimation**: Initially assumed MCP output spilled to disk around 8–10KB; controlled A/B logs proved the actual ceiling is **~4KB** (`maxCharacters=4000` plus metadata still triggered truncation).
4. **Excluded / failed infrastructure runs**:
   - In Phase 1 (`agent-base-phase1-eval-20261201`), 2 isolated runs (`S5/arm1m_map` and `T8/arm2_overlay`) failed at startup with host `NOT_FOUND (code 404)` and were cleanly re-run rather than counted as model failures.
   - Early `web-retrieval-ab-20261201` runs hit Exa's anonymous `429` rate limit (~50/day), triggering fallback paths; later 4-category tests separated "with API key" vs "simulated 429 fallback" explicitly.
5. **Fixture flaws disclosed by independent review**:
   - `T3` in `cognitive-expansion-ab-20261204` shipped a broken starter test script; scoring used a clean replacement verifier (`eval_t3_clean`).
   - `T4` in `cognitive-expansion-ab-20261204` contained a starter docstring hinting at SQLite connection/WAL issues, weakening the external DuckDB bias test.

---

## 3. Limitations & Non-Extrapolation Boundaries

- **Single host & model family (Studies 01–06)**: All controlled runs in Studies 01–06 were executed on **Antigravity** (Windows 11) using **`Gemini 4 Hydrogen`** (`flash` / `inherit`) and **`Gemini 3.5 Flash Lite`** (`flash_lite`). Do **not** extrapolate these latencies, truncation limits (~4KB), or rule-following rates directly to Claude Code, Codex CLI, OpenAI GPT models, or Anthropic Claude models without re-testing. (Study 08 adds a bounded 4-case prompt-level `engineering-review` eval on Claude Code and Codex CLI, which does not generalize to long-horizon reliability.)
- **Small per-cell sample sizes**: Per-task repeats ranged from `n=1` (Cognitive Expansion 35 runs, Prompt Refactor 20 runs) to `n=2` (Trigger A/B 44 runs). Findings identify clear mechanisms and failure modes, not population-level statistical guarantees.
- **Language & translation boundary**: All original empirical runs tested **Simplified Chinese** instructions and prompts. This release provides faithful **English translations** decoupled from local private scripts; see [Provenance & Sanitization](../docs/provenance-and-sanitization.md) for what has and has not been re-verified.
