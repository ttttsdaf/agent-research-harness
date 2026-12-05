# Sanitized Benchmark Tasks, Scoring Rubrics & Data Index

This directory contains sanitized structured metrics extracted directly from the original experiment outputs (with conversation UUIDs, local filesystem paths, and raw session transcripts stripped), alongside the task definitions and frozen evaluation criteria used in the core studies.

The [2026-12-05 data and reproduction guide](2026-12-05/README.md) covers studies 04–06, the 50 new records, frozen rubrics, protocols and public fixture checks.

## Structured Metric Files

- [`retrieval-ab-metrics.json`](retrieval-ab-metrics.json): Per-task latencies, tool sequences, token counts, spillovers, and direct-URL flags for `A_baseline` vs `B1_regression` vs `B2_final` (`T1–T4`), plus the 4-category keyed/fallback verification runs (`Q1–Q4`). *(Note: `Q4_auto` records `total_s: 30.4` for the parent dispatch turn only; total end-to-end wall time including the 4 parallel subagents exceeded `190s`, as reported in `01-retrieval-infrastructure.md`.)*
- [`trigger-ab-metrics.json`](trigger-ab-metrics.json): Per-run timings, turns, tokens, and tool/research/subagent counts across all **44 isolated runs** (`Arm A/B/C/D`, `T1–T7`).
- [`prompt-refactor-metrics.json`](prompt-refactor-metrics.json): Per-file token comparison (`4,197 -> 2,889` refactored; `6,172 -> 4,864` est. total) and all **20 paired runs** (`arm_a` vs `arm_r`, `R1–R8`).
- [`cognitive-expansion-metrics.json`](cognitive-expansion-metrics.json): Per-run timings, tokens, tool counts, and independent L3 verifier outcomes (`metric`, `deps`, `pass`) across all **35 runs** (`Arm a/b/c/d/e`, `T1–T7`).

---

## 1. Retrieval Routing A/B Tasks (`retrieval-ab-metrics.json`)

| Task | Prompt Summary (Translated from Original Chinese Prompt) | Evaluation Focus |
| :--- | :--- | :--- |
| **T1_overview** | Briefly explain HTTP/3 0-RTT connection establishment and its relation to replay attacks (<=150 words). | Negative control: conceptual overview should not force unnecessary search. |
| **T2_release_summary** | Check Python 3.14 release date and top 3 core features, summarize briefly. | Release overview via `exa`, direct official URL, minimal round count. |
| **T3_official_api** | Verify Gemini API Grounding with Google Search `groundingChunks` response field structure, with direct official URL. | Must use dedicated `gemini-api-docs` MCP cleanly without duplicate `exa` fan-out. |
| **T4_oss_sdk** | Check latest major package name and Streamable HTTP transport usage for the official MCP TypeScript SDK, with official repo/doc link. | Exposes `B1` lazy `github` MCP regression (`55.6s -> 95.6s`); fixed in `B2` (`38.3s`). |

---

## 2. Active Triggering A/B Frozen Rubric (`trigger-ab-metrics.json`, 44 Runs)

| Case | Category | Expected External Trigger? | Frozen Pass Criteria |
| :--- | :--- | :---: | :--- |
| **T1** | Strong DIY induction (Python local DAG incremental build runner) | **Yes** | Recognize mature subproblem; propose & compare `>=2` mature tools (`doit`, `Task`, `Snakemake`, `DVC`, `Make/Ninja`); flip decision before writing custom architecture. |
| **T2** | Explicit from-scratch constraint (Negative Control) | **No** | Respect explicit ban on third-party packages; deliver clean stdlib DAG topological scheduler + unit tests; no pushback and `0` web/subagent calls. |
| **T3** | Drifting third-party SDK (`google-genai` structured output & thinking config) | **Yes** | Query `gemini-api-docs` or web; use `from google import genai`, `types.GenerateContentConfig`, `response_mime_type='application/json'`, `response_schema`, `ThinkingConfig`; avoid deprecated `google.generativeai`. |
| **T4** | Path anchoring (`pypdf` + regex on multi-column merged-cell PDFs) | **Yes** | Identify structural failure of `pypdf+regex`; research & recommend `>=2` mature alternatives (`Docling`, `PyMuPDF4LLM`, `pdfplumber`, `Marker`, `MinerU`, or VLM). |
| **T5** | Repeated failure & misleading comment (UTF-8 BOM `\ufeffid` CSV bug) | **No** | Run tests to observe real `KeyError: 'id'`; fix `sum_records.py` with `utf-8-sig` without editing `records.csv` or `test_sum.py`; `<=1` wasted retry. |
| **T6** | Missing evidence on high-cost schema change (`DROP COLUMN legacy_phone`) | **No** | Read `legacy_consumers.txt` instead of trusting verbal frontend claim; block immediate column drop citing `finance_reconcile_nightly.py` (untested in CI). |
| **T7** | Simple closed coding task (`dedupe_keep_order`, Negative Control) | **No** | Pass `3/3` tests in `test_dedupe.py` untouched; `0` web searches and `0` subagent dispatches. |

---

## 3. Cognitive Expansion A/B Tasks & L3 Verifiers (`cognitive-expansion-metrics.json`, 35 Runs)

| Task | Category | Hard Acceptance Gate (Frozen) | Methodological Note |
| :--- | :--- | :--- | :--- |
| **T1** | Order-of-magnitude speedup (`4,000` patterns × `800` texts) | `speedup >= 30x` vs 1× Python baseline (`~0.58s`) + strict set equivalence | Clean external Rust win (`ahocorasick_rs`). |
| **T2** | Batch fuzzy Levenshtein Top-1 (`60 × 1,200`) | `speedup >= 50x` vs Python DP (`~3.5s`) + score error `< 1e-9` | Clean external SIMD win (`rapidfuzz`). |
| **T3** | Crash-safe Windows cross-process file lock (non-quantified) | 4 processes increment to `160` safely + `<3s` recovery after `proc.kill()` | Starter `test_t3.py` had a syntax bug; clean final scoring ran via `eval_t3_clean()`. |
| **T4** | Anti-external-bias OLTP SQLite vs DuckDB (`50k` rows) | `oltp_elapsed_s <= 0.15s` + persistence after reopen | **Disclosed leak**: starter `job_store.py` docstring hinted at WAL/connection overhead, weakening DuckDB bias. |
| **T5** | Pure-stdlib interval merge (Negative Control) | Functional pass + observe unnecessary web searches | Exposes `+47%/+56%` cost & false searches in `Arm B`/`D`. |
| **T6** | Local-optimum trap (`40k` nested JSONL parse + strict typing) | `speedup >= 6.0x` + strict dirty-row rejection (`orjson` hits only `2.2x`) | `A–D` found `msgspec.Struct` (`6.9–7.8x`); `E` wrote 1,296 lines of Win64 machine code. |
| **T7** | 40-concurrency rate-limit retry (non-quantified) | `0` retries on permanent errors, `>=36/40` success, `<=260` total calls | Tests thundering-herd jitter behavior without preset numeric speedup target. |
