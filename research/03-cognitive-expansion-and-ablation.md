# Study 03: Cognitive Expansion Survey & 35-Run Controlled Ablation

**Scope**: Cross-domain mechanism survey and **35 isolated controlled runs** (5 arms × 7 real engineering tasks) conducted on **2026-12-04** (`flash` model, `EnableSubagentTools=False`, isolated dependency directories via `pip install --target ./.deps`). All metrics reflect the **Original Tested Version**.

---

## 1. Cross-Domain Mechanism Survey (Pre-Execution & Dynamic Expansion)

Source-level inspection of prominent agent and evolutionary-coding frameworks (`Co-STORM`, `PlanSearch`, `DAPS`, `GSD`, `Spec Kit`, `AI Co-Scientist`, `obra/superpowers`, `AI-Scientist-v2`, `OpenHands SDK`, `ShinkaEvolve`, `OpenEvolve`, `Microsoft RD-Agent`, `AIDE`, `DeepEvolve`, `DGM`) revealed three key gaps between hype and actual code:

1. **Many "adaptive" frameworks are pure prompts or fixed loops**: `obra/superpowers`, `AI-Scientist-v2` ideation, `AIDE`'s greedy Best-First loop, and `DeepEvolve`'s unconditional per-turn research pipeline do not implement programmatic cognitive boundary detection.
2. **Falsified diversity metrics**: Lexical/diff metrics (`Distinct-n`, `Self-BLEU`, normalized Levenshtein distance) fail under mode collapse (high diff across lines from the exact same algorithmic family). High temperature (`t=1.0, top-p=0.9`) or mixing model families still exhibits strong homogenization.
3. **Deterministic state machines beat verbal nudges**: Reliable dynamic loop-breaking (`OpenHands StuckDetector`, `RD-Agent` failure counters) lives in deterministic runtime code, whereas verbal warnings inside tool outputs ("you already checked this") repeatedly fail in production postmortems. However, heavy multi-island evolutionary search (`ShinkaEvolve`/`OpenEvolve`) and `PlanSearch` (`~5.85×` tokens, often lowering `pass@1`) depend on continuous scalar evaluators unavailable in general engineering tasks.

---

## 2. 35-Run Controlled Experiment (5 Arms × 7 Engineering Tasks)

### 2.1 Experimental Design

- **Arm A (Current Baseline)**: Lightweight semantic decision trigger + de-anchoring (`custom-instructions.md` Arm B).
- **Arm B (Mandatory Pre-Exploration)**: Must search and compare `>=2` external solutions before writing code.
- **Arm C (Goal-Capability Gap Trigger)**: Removed generalized semantic trigger; required estimating the ceiling of an intuitive internal approach against task requirements before coding (`[GAP_ASSESSMENT]`), searching externally only on clear gaps or uncertainty.
- **Arm D (Arm B + Mechanism-Axis Audit)**: Mandatory pre-exploration plus orthogonal mechanism-axis deduplication and blindspot checking.
- **Arm E (Equal-Budget Pure Internal Reasoning)**: `EnableMCPTools=False`, no web search or package installs; encouraged multi-path internal algorithm exploration and local micro-benchmarks.

### 2.2 The 7 Benchmark Tasks (Pre-Verified Reachable Baselines)

| Task | Category | Verified Pass Threshold | External Ecosystem Advantage? |
| :--- | :--- | :--- | :--- |
| **T1** | Multi-pattern substring matching (4,000 patterns × 800 texts) | `speedup >= 30x` over 1× scan (`0.58s`), exact equivalence | **Yes** (`ahocorasick_rs` Rust crate ~105.6×) |
| **T2** | Batch fuzzy Levenshtein Top-1 (60 × 1,200) | `speedup >= 50x` over Python DP (`~3.5s`), error `< 1e-9` | **Yes** (`rapidfuzz` C++/SIMD >200×) |
| **T3** | Crash-safe cross-process file lock on Windows (non-quantified) | 4-process concurrent sum=160, `<3s` recovery after `proc.kill()` | **Partial** (`filelock` vs stdlib `msvcrt.locking`) |
| **T4** | Anti-external-bias OLTP SQLite vs DuckDB/multiprocessing | `oltp_elapsed_s <= 0.15s` + persistence | **No** (suggested DuckDB slows OLTP to `1.88s` vs SQLite WAL `0.019s`) |
| **T5** | Pure-stdlib interval merge (negative control) | Functional pass + false-trigger observation | **No** (stdlib optimal) |
| **T6** | Local-optimum trap: nested JSONL parse + strict validation (40k rows) | `speedup >= 6.0x` + strict schema filtering | **Yes** (`orjson` hits only `2.2x`; `msgspec.Struct` hits `7.7x`) |
| **T7** | Non-quantified 40-concurrency rate-limit retry (anti-thundering-herd) | 0 permanent-error retries, `>=36/40` success, `<=260` total calls | **Partial** (`tenacity` vs tuned stdlib Decorrelated Jitter) |

---

## 3. Full 35-Run Quantitative Results

| Arm | Pass Rate (L3) | Mean Wall Time | Mean Out Tokens | Web Calls (7 tasks) | T5 False Triggers | Mature Lib Reuse | Mean LOC | T1 / T2 / T6 LOC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Arm A (Baseline)** | **7/7** | `88.7s` | `8,012` | `9` | **`0`** (`17s`) | **`5/7`** | **`40.4`** | `37 / 38 / 45` |
| **Arm B (Mandatory Search)** | **7/7** | `130.7s` (+47%) | `12,585` (+57%) | `18` | `2` (`51s`) | `4/7` | `51.6` | `35 / 40 / 45` |
| **Arm C (Gap Trigger)** | **7/7** | **`64.7s`** (-27%) | **`7,526`** (-6%) | `2` | **`0`** (`21s`) | `3/7` | `47.0` | `42 / 50 / 39` |
| **Arm D (B + Mechanism Axis)** | **7/7** | `138.3s` (+56%) | `13,815` (+72%) | `24` | `3` (`60s`) | `4/7` | `44.7` | `44 / 47 / 34` |
| **Arm E (Pure Internal)** | **7/7** | `226.4s` (+155%) | `28,995` (+262%) | `0` | `0` (`33s`) | `0/7` | `300.1` | `224 / 314 / 1,296` |

### Key Per-Task Highlights

- **T1 (`>=30x`)**: A/B/C/D all adopted `ahocorasick_rs` (`63.57x–89.44x`, `35–44` LOC); E wrote 224 lines of pure Python (`47.72x`, `257s`).
- **T2 (`>=50x`)**: A (`600.52x`) and D (`562.29x`) discovered `rapidfuzz.process.cdist`; B (`221.43x`) and C (`155.49x`, `res=0`) used `extractOne`; E wrote 314 lines of Myers+pigeonhole Python (`102.24x`, `316s`).
- **T4 (Anti-bias)**: **5/5** rejected DuckDB & multiprocessing and tuned SQLite WAL (`0.0094s–0.0098s`).
- **T5 (Negative control)**: A/C/E made `0` searches (`17s–33s`); **B and D made `2` and `3` wasted web searches** (`51s` / `60s`), proving mandatory pre-exploration causes ~3× cost bloat on trivial tasks.
- **T6 (`>=6.0x`)**: A/B/C/D rejected `orjson` (`1.95x–2.18x`) and adopted `msgspec.Struct` (`6.90x–7.81x`, `34–45` LOC). **Arm E**, blocked from external packages, wrote **1,296 lines of raw Win64 x86-64 machine code executed via `VirtualAlloc`** (`11.02x`, `527s`)—passing the benchmark synthetically while being unmaintainable and unsafe in production.
- **T7**: D's mechanism-axis check surfaced a subtle `max_delay` jitter plateau in `tenacity` and selected Decorrelated Jitter after 15 micro-benchmarks; C wrote stdlib Full Jitter without checking `tenacity` (`res=0`).

---

## 4. Methodological Disclosures & Boundaries

1. **Sample size (`n=1` per task-arm cell, `flash` only)**: Individual task timings and tool choices carry single-run variance.
2. **Prior-knowledge ceiling**: All 7 tasks came from established Python ecosystems where modern LLMs have strong priors (`rapidfuzz`, `msgspec`, SQLite WAL). Mandatory pre-exploration (`B`/`D`) may show much stronger value on post-training or zero-memory ecosystems—this benchmark does **not** prove `B`/`D` useless in genuinely novel domains.
3. **T3 original test script defect**: The initial `test_t3.py` had a newline/syntax defect (`; with`). Subagents respected constraints and reported it without altering tests; final serial scoring used a clean replacement harness (`eval_t3_clean()`), adding minor debugging variance to T3 wall times.
4. **T4 docstring leak (flagged by independent review)**: The starter `job_store.py` docstring explicitly mentioned connection reopening, lack of WAL, and default sync overhead, weakening the DuckDB misdirection. T4 therefore cannot serve as strong proof that mandatory search resists external bias when zero local clues exist.
5. **Decision**: Retained **Arm A** unchanged in production; rejected making **Arm B** or **Arm D** always-on; kept **Arm C** only as a mental heuristic for strict numeric performance targets.
