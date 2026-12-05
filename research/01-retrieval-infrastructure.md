# Study 01: Retrieval Infrastructure, Latency Breakdown & Routing A/B

**Scope**: Three controlled studies conducted on **2026-12-01** on Windows Antigravity (`flash` = `gemini-4-hydrogen-tiered-high`, plus `flash_lite` = `gemini-3.5-flash-lite` boundary check). All measurements reflect the **Original Tested Version** (Simplified Chinese rules).

---

## 1. Search & Fetch Tool Benchmark (7+2 Search Scenarios, 4 Page Fetches)

We compared Antigravity's built-in `search_web` against remote MCP servers (`Exa MCP` with `?dynamicHighlights=true`, `Parallel MCP`) and a local search CLI (`DeepSeek Search`) across 7 engineering search scenarios (technical docs, Chinese API specs, OSS discovery, version checks, etc.) plus 2 Chinese-only query checks.

| Metric | Built-in `search_web` | `Exa MCP` (`?dynamicHighlights=true`) | `Parallel MCP` | `DeepSeek Search` |
| :--- | :--- | :--- | :--- | :--- |
| **Single search latency** | 17–38s (mean ~27s) | **0.66–0.75s** | 0.94–1.58s | 0.33–0.60s |
| **Direct URL rate** | **0%** (Google redirect URLs) | **100%** | **100%** | **100%** |
| **Primary-source hit rate (7+2)** | 5/7 | **9/9** | **9/9** | 6/9 (mirror/repost noise) |
| **Est. tokens per search** | ~800–1,500 | **~2,400–4,300** (5 dynamic highlights) | ~6,900–10,100 (10 excerpts) | ~2,500–5,000 |
| **Always-on tool surface** | 1 built-in | **2 tools** (`web_search_exa`, `web_fetch_exa`) | 7 tools | 0 MCP tools (CLI) |
| **Rate limit / cost** | Included in host quota | \$0 anon (50/day, QPS=2) or free key | \$0 anon / \$5 mo card-linked | ~\$0.00075/query |

For 4 targeted page fetches (Chinese official docs, English official docs, GitHub repo, modern product page):
- `search_web`: **0/4** (no URL fetch capability).
- `Exa web_fetch_exa`: **4/4** in **0.50–0.66s** (~3,080 chars at default 3,000-char limit).
- `Parallel web_fetch`: **4/4** in 1.06–1.45s (5,846–12,824 chars, `objective`-filtered).

**Selection decision**: Adopted `Exa MCP` (`?dynamicHighlights=true`) for its 2-tool footprint, primary URL fidelity, and low token overhead; rejected `Parallel MCP` as always-on due to 7-tool surface and 2–3× token cost.

---

## 2. End-to-End Latency Breakdown (51s Baseline -> 4.0–4.9s / 26.5–29.0s)

A cold-start baseline session taking **~51.0s** (re-run: **74.9s**) was decomposed turn-by-turn from raw transcripts:

1. **Silent rule skip (+16.0s)**: The initial `web-retrieval.md` lacked `trigger: always_on` YAML frontmatter, so new sessions never loaded it. The model defaulted to 3 slow built-in `search_web` calls.
2. **Lazy MCP schema discovery (+3.0s)**: Without `eager: true`, the model spent an extra turn reading `web_search_exa.json` / `web_fetch_exa.json`.
3. **Host ~4KB truncation spillover (+12–18s)**: Large MCP responses spilled to disk (`output.txt`), forcing 2–4 extra serial `read_file` turns. (Initially estimated at 8–10KB; controlled A/B runs later proved the actual host truncation threshold is **~4KB**.)
4. **Model reasoning floor (15–29s on `flash`)**: Even with 1s search, `flash` (`gemini-4-hydrogen-tiered-high`) spent ~3–8s per planning turn and ~7–11s on final synthesis, plus voluntary cross-checks. Running the identical Condition C config on `flash_lite` (`gemini-3.5-flash-lite`) dropped total end-to-end latency to **4.0–4.9s**.

### Controlled Comparison (`flash` model, cold-start sessions)

| Task | Condition | First-Token Delay | Total Time | LLM Turns | `search_web` | `exa` | Spillovers | Total Input Tokens |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **T1** DeepSeek API | A: Lazy + uninjected rule | 44.0s / 65.0s | 51.0s / 74.9s | 7 / 9 | 3 / 3 | 3 / 2 | 2 / 2 | 36,755 / 48,608 |
| **T1** DeepSeek API | B: Pure Eager (no rule) | 21.0s | 27.6s | 4 | 2 | 4 | 0 | 33,275 (-32%) |
| **T1** DeepSeek API | **C: Eager + Rule** | **18.0s** | **29.0s** | 4 | **0** | 5 | **0** | **32,970 (-32%)** |
| **T2** PEP 779 | A: Lazy + uninjected rule | 40.0s | 47.3s | 6 | 2 | 0 | 0 | 34,271 |
| **T2** PEP 779 | B: Pure Eager (no rule) | 13.0s | 19.9s | 3 | 1 | 2 | 0 | 26,485 (-23%) |
| **T2** PEP 779 | **C: Eager + Rule** | 19.0s | 26.5s | 4 | **0** | 2 | 1 | 29,411 |

Eager schema overhead measured **2,093 bytes (+605 to +625 first-turn tokens)**, cached on subsequent turns—strongly net-positive against the 15–30s and 10–15k total input tokens saved by avoiding `search_web` fallback and schema reads.

---

## 3. Routing Rule A/B & Keyed 4-Category Verification

### 3.1 Rule Iteration: A -> B1 (Regression) -> B2 (Final)

Tested across 4 cold-start tasks (`T1` conceptual overview, `T2` Python 3.14 release summary, `T3` Gemini API Grounding `groundingChunks` verification, `T4` MCP TypeScript SDK check):

- **Baseline A issues**: Co-fired `gemini-api-docs` and `exa` on T3 (16 calls, 59.1s); used `site:` inside Exa queries on T4 (10 Exa calls, 55.6s); `maxCharacters=4000` still exceeded the host's **~4KB** output ceiling.
- **Negative Result — B1 Regression**: B1 instructed the model to route GitHub repository/release lookups to the lazy `github` MCP. On T4, the model performed **5 schema reads + 20 `github` API calls**, worsening latency from `55.6s` to **`95.6s`** (58,421 input tokens).
- **B2 Fix**: Restricted lazy `github` MCP strictly to specific Issues, PRs, or source files, keeping general SDK/repo overviews on Eager `exa`; lowered `maxCharacters` to `3000`.
  - **Aggregate T2+T3+T4 (A vs B2)**: Total time **`129.6s -> 95.2s (-26.5%)`**, Exa calls **`17 -> 7 (-58.8%)`**, total input tokens **`112,530 -> 93,418 (-17.0%)`**, with 3/3 primary direct URLs preserved.

### 3.2 Keyed Exa vs Built-in `search_web` Across 4 Task Categories (`flash`)

After injecting a free Exa API key via `headers["x-api-key"]` (eliminating anonymous 429 rate limits), we ran a 3-arm test (`Native` forced `search_web`, `Exa` forced `exa`, `Auto` B2 routing):

| Task Category | Arm | Mean / Run Latency | Tool Calls & Evidence Quality |
| :--- | :--- | :---: | :--- |
| **Q1** Simple real-time fact (2 repeats) | Native | 57.7s (65.4s / 49.9s) | `search_web` × 7 / 6; hit empty-summary retries; correct numbers, **0 official direct URLs** |
| | Exa | **15.3s** (17.0s / 13.6s) | 1–2 calls; exact wording + `federalreserve.gov` official direct URL |
| | Auto (B2, anon 429 fallback) | 47.3s (28.6s / 66.0s) | Hit anonymous 429 and immediately fell back to `search_web` / local fetch; 100% accurate with direct URL |
| **Q2** Mature OSS discovery | Native | 37.9s | `search_web` × 3; identified candidates, no repo URLs |
| | Exa | 42.2s | `exa` × 4 (0 errors); same candidates + 3 direct GitHub repo URLs and finer comparison |
| | Auto (B2) | **34.6s** | Autonomously picked `exa` × 2 (0 errors); fastest overall + direct repo links |
| **Q3** Official API verification (2 repeats) | Native | 95.3s (102.0s / 88.5s) | `search_web` × 13 / 12; repeated re-searches due to missing full text, no official direct URLs |
| | Exa (keyed) | **41.3s** (37.3s / 45.2s) | `exa` × 3 / 4; verified exact 2026 params + 5 official `developers.openai.com` URLs |
| | Auto (keyed) | **45.3s** (48.4s / 42.1s) | 100% autonomous `exa` selection (× 5 / 4), 6 official direct URLs |
| | Auto (429 fallback) | 146.2s (164.7s / 127.6s) | On simulated 100% Exa 429, immediately fell back to `search_web` + local fetch; verified all params |
| **Q4** Complex open research | Native | 165.6s | `search_web` × 17; redirect links only, lacked primary PR/Issue evidence |
| | Exa (keyed) | **153.7s** | `exa` × 15; 11 primary URLs incl. PR/Issue citations and benchmark data |
| | Auto (keyed) | >190s | Autonomously dispatched 4 parallel `web-researcher` subagents to isolate context; longer wall time than single-agent |

**Remaining bottleneck**: Once tools are Eager and Exa is keyed, tool discovery overhead drops to `0.0s` and network fetches account for `15%–35%` (`2–15s`) of standard tasks; **`65%–85%`** of wall-clock latency comes from high-reasoning model thinking and final text generation.
