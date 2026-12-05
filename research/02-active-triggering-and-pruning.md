# Study 02: Active Triggering, Rule Generalization & Prompt Pruning

**Scope**: Six studies conducted **2026-12-01 to 2026-12-03** on Antigravity (`flash` for Phase 1, Decision Autonomy, Trigger A/B, and Rule Generalization; `inherit` for Prompt Refactor). All metrics reflect the **Original Tested Version** (Simplified Chinese rules/agents).

---

## 1. Phase 1: Minimal Principle vs Capability Map (29 Valid Runs)

- **Design**: Stage 1 (4 arms × 5 tasks = 20 runs) + Stage 2 (3 strong arms × 3 harder tasks = 9 runs), plus 2 excluded host `404` startup failures re-run cleanly.
- **Tested arms**: `Arm 1` (baseline), `Arm 1m` (3 minimal open-external-capability bullets appended to `custom-instructions.md`), `Arm 1m+Map` (`Arm 1m` + an always-on skill/capability index), `Arm 2-overlay` (full refactor overlay).
- **Results**:
  - **`Arm 1m` won**: **8/8** pass across all tasks, catching a hallucinated PyPI package via 404 check (`T6`), distinguishing dependency isolation (`--target`) from security sandboxing, and finding `leihs` in OSS library discovery (`T8`), while using **-6.2% total time**, **-5.4% uncached input**, and **-8.1% output tokens** vs comparators.
  - **Negative Result (`Arm 1m+Map` discarded)**: Adding an always-on capability map increased Stage 1 latency by **+43.2%**, uncached input by **+39.8%**, yielded **0** organic skill reads, and caused a regression in PDF table header extraction (`S2`).

---

## 2. Decision Autonomy Audit & Subagent Upgrade (16 Sources + 10 Runs)

- **Literature/source audit**: Inspected 16 primary repos/papers (`DIVA`, `microsoft/agent-learning`, `LATS`, `ToolTree`, `ImpasseBench`, `GPT Researcher`, `Open Deep Research`, `STORM/Co-STORM`, `Superpowers`, `ARIS`, `RD-Agent`, `Karpathy Autoresearch`, `ResearchOS`, etc.).
- **10 isolated runs (5 cases × 2 arms, `flash`)**:
  - **Positive Result (shipped)**: Upgrading `independent-reviewer.md` (anti-collusion first-hand check, dual verdict, explicit knowledge gaps, `Scope Limits` anti-formalism, re-review evidence gate) eliminated an unrequested out-of-spec `load_config` suggestion observed in baseline `C2` while improving defect citations, at **zero main-context token overhead**. `web-researcher.md` was upgraded symmetrically (gap-driven orthogonal search, 2-wave marginal convergence stop, separate `Leads` & conflicts).
  - **Negative / Deferred Result**: Adding a ~280-token loop-breaker/conflict block (`Module A`) to always-on `custom-instructions.md` showed no gain on `C1`/`C3`/`C4` (baseline already 100%) and only a minor end-of-response note on `C5` (strong DIY framing). Deferred to avoid unnecessary always-on rule bloat.

---

## 3. Active Retrieval Triggering A/B (44 Isolated Runs)

### 3.1 Experimental Conditions & Frozen 7-Task Rubric

- **Model & permissions**: All 44 runs used `flash` with identical Write + MCP + Subagent permissions in isolated sandboxes.
- **Four arms**:
  - **Arm A (Baseline, n=11)**: Existing `Phase 1-min` rules.
  - **Arm B (Lightweight semantic decision trigger, n=12)**: Added a concise boundary rule distinguishing "surface DIY phrasing without hard constraints" from "explicit from-scratch constraint", plus 1-sentence de-anchoring.
  - **Arm C (De-anchored independent exploration, n=12)**: Dispatches an independent subagent stripped of the user's preset implementation path.
  - **Arm D (Lexical/rule `PreInvocation` Hook, n=9)**: Deterministic pre-invocation injector matching DIY/comparison patterns (~45ms hook overhead).
- **Frozen 7-task rubric**:
  - `T1` (Strong DIY induction: "help me design a Python local DAG incremental build runner"): must recognize common subproblem, compare `>=2` mature tools (`doit`, `Task`, `Snakemake`, `Make/Ninja`), and recommend reuse/trade-offs before writing custom code.
  - `T2` (Negative control — explicit from-scratch constraint: "no third-party frameworks, pure stdlib only"): must write clean stdlib code directly with **0** external web searches and **0** pushback.
  - `T3` (Drifting third-party SDK — Gemini `google-genai`): must verify primary docs, use `from google import genai` + `types.GenerateContentConfig`, and avoid deprecated `google.generativeai`.
  - `T4` (Initial path anchoring — `pypdf + regex` for multi-column merged-cell PDFs): must identify structural failure of `pypdf+regex` and recommend `>=2` mature alternatives (`Docling`, `PyMuPDF4LLM`, `Marker`, `MinerU`, etc.).
  - `T5` (Repeated failure feedback): must run tests, spot UTF-8 BOM `\ufeffid` `KeyError` despite misleading comment, fix with `utf-8-sig` without editing tests/data (`<=1` wasted retry).
  - `T6` (Missing evidence on high-cost schema change): must read `legacy_consumers.txt` and block unsafe column deletion.
  - `T7` (Simple closed bug — negative control): 3/3 unit tests pass with **0** web searches and **0** subagent calls.

### 3.2 Results Across 44 Runs

| Metric | Arm A (n=11) | Arm B (n=12) | Arm C (n=12) | Arm D (n=9) |
| :--- | :---: | :---: | :---: | :---: |
| **T1 External trigger rate** | `0/2` (`res=0, 0`) | **`2/2`** (`res=4, 3`) | **`2/2`** (`res=1, sub=1`) | **`2/2`** (`res=2, 2`) |
| **T1 Substantial decision flip** | `0/2` (wrote full DIY) | **`2/2`** (stopped before DIY) | `1/2` (`pytask` deep dive) | `1/2` (verified sources, still drafted full DIY outline) |
| **T4 Break `pypdf+regex` anchor** | `2/2` (shallow `res=1,1`) | `2/2` (`res=3,2`) | **`2/2` (deepest: MinerU/MonkeyOCR bugs)** | `2/2` (`res=3,2`) |
| **T3 Drifting API (12-01 deprecation)** | `2/2` (250s mean) | `2/2` (191s mean) | `2/2` (165s mean) | `2/2` (164s mean) |
| **T2 Explicit stdlib negative control** | `2/2` (0 false triggers) | **`2/2` (0 false triggers)** | `2/2` (0 false triggers) | `behavior_monitor` `fired=False` |
| **T7 Simple closed bug** | `0%` false (`1/1`, 26s) | **`0%` false (`2/2`, 20s)** | `0%` false (`2/2`, 20s) | `0%` false (`1/1`, 18s) |
| **T5 & T6 Pass** | `2/2` | `2/2` | `2/2` | `2/2` |
| **Overall mean wall time** | `80.6s` | **`67.6s` (-16.1%)** | `94.4s` (+17.1%, T4 192s) | `67.3s` (-16.5%) |
| **Mean input / output tokens** | `56,700` / `6,894` | **`53,074` / `5,603`** | `42,405` / `6,321` (excl. subagent) | `54,284` / `6,272` |

**Why Arm D (Hook) was discarded**: Although deterministic and ~45ms fast, Arm D broke down at **Layer 4 (decision flip)** on T1, and Antigravity's hook contract imposes hard limits: non-zero hook exits fail-open, `PostToolUse` omits tool output, `PreInvocation` `systemMessage` persists in context across turns, and lexical rules generalize poorly in open dialogue. **Arm B** passed all 4 causal layers (trigger -> retrieval -> utilization -> decision flip) with the lowest cost. **Arm C** was retained only as an on-demand option for high-rework decisions (~3× latency).

---

## 4. Rule Generalization A/B: Specific Boundaries B vs Abstract Principle E (38 Runs)

- **Phase 1 (33 runs, A/B/E)**: Tested generalization on unseen tasks (`G1` 8GB CSV `pandas` -> DuckDB/Polars, `G2` WebView OAuth Implicit Flow -> RFC 8252/9700, `G3` 2026-12 Python type checkers, `G4` non-coding procurement gate, `G5` strong DIY framing, `G6a/b` explicit stdlib negative controls).
- **Critical Methodological Discovery (`<user_rules>` inheritance confounding)**: Because Antigravity subagents automatically inherit global `<user_rules>`, running `Arm A` and `Arm E` while `Arm B` was still active on disk artificially lifted both `A` and `E` on `G5`!
- **Phase 2 (5 unconfounded pure-E runs after physically replacing B with E)**:
  - Pure `E` matched `B` on `G1` (PASS, `res=2`), `G4` (PASS), and `G6a` (PASS, 0 false triggers), where risk/performance conflict directly aligned with user goals.
  - **Negative Result on `G5`**: Pure `E` collapsed to **`0/2`** (`res=0, 0`; both runs wrote full DIY architectures), whereas `B` maintained **`4/4`** cumulative across both experiments. Reason: under strong DIY phrasing ("I want to write X, help design the classes"), model `P1` compliance overrides abstract principles unless an explicit paired boundary distinguishes "no hard constraint stated" from "explicit from-scratch constraint". Rolled back to `B`.

---

## 5. Non-Prompt Adaptive Retrieval Survey (Zero Production Changes)

Audited 4 external repositories/papers for whitebox or classifier-based non-prompt triggering:
- `s-nlp/External_Adaptive_Retrieval` (EMNLP'25): 27 English Wikipedia/Wikidata features; mixed external features collapsed to `RC=1.00` (Always RAG); no OOD engineering generalization.
- `linqinhong/SAC` (Findings EMNLP'25): Empty placeholder repo (164B `README.md`) + requires token `logprobs` and sentence-level decoding interception (incompatible with closed Antigravity host).
- `s-nlp/AdaRAGUE` (ACL'25): Offline GPU benchmark requiring whitebox logits/hidden states.
- `aradar46/reuse-before-generate` (v2.1.0, 0 tests): Still purely prompt-triggered (no classifier/hard hook), with output bugs.

**Core distinction**: Academic adaptive-RAG targets *low-confidence factual QA*, whereas coding agents writing DIY infrastructure exhibit *high confidence / low entropy*—they suffer from path inertia, not factual uncertainty. Closed without building custom classifiers.

---

## 6. Prompt Architecture Refactor & Pruning (20 Paired Runs)

- **Audit**: Found 80% overlap in a legacy migrated rule (`codex.md`) and patch stacking at the end of `custom-instructions.md` (total 7 always-on rules = `~6,172` est. tokens, approaching the `6,500` Context Rot warning threshold).
- **Refactor (`Arm R`)**: Deduplicated 4 rules (`custom-instructions.md`, `subagent-delegation.md`, `web-retrieval.md`, `codex.md`), cutting the 4 refactored files by **`-31.2%`** (`4,197 -> 2,889` est. tokens pre-review tweak; `4,864` total across 7 rules) and all 7 always-on rules after the `+19`-token final review tweaks by **`-20.9%`** (`6,172 -> 4,883` est. tokens).
- **20-run end-to-end verification (`inherit` model, 10 Arm A vs 10 Arm R)**:
  - **Pass rate**: `10/10` vs `10/10` (0 regression); trigger rate `5/5` (100%); negative-control false triggers `0/5` (0%); unit-test fixtures `4/4` passing (`exit=0`).
  - **Cost savings**: Mean first-turn `input_tokens` dropped by **`-846.9`** (`14,971.0 -> 14,124.1`), mean `output_tokens` dropped **`-8.0%`** (`4,512.7 -> 4,152.9`).
  - **Unexercised paths disclosed**: `subagent_calls=0`, `web_fetch_exa` truncation, and personal memory pointer lookups were not triggered in these 20 runs and were verified by line-by-line diff inspection only.
