---
trigger: always_on
description: "Web retrieval routing, rate-limit fallback, truncation guard, and timely convergence"
---

# Web Retrieval & Primary-Source Verification

Choose the retrieval path based on question type and evidence requirements. **Do not make duplicate concurrent calls across multiple search engines or an existing eager dedicated documentation MCP (such as `gemini-api-docs`) for the same query.**

## 1. Complementary Routing & Fallback

- **Quick overview / no direct URL or full source text needed**: Use built-in `search_web` (compact summary, no extra quota limit, though links are redirect URLs without full text).
- **Primary official direct URLs, exact fields/clauses, SDK usage, or full page fetching**: Use `exa` MCP (`web_search_exa` / `web_fetch_exa`). Describe the ideal target page in natural language and state a clear `objective`; do not pack `site:` operators into Exa queries.
- **Dedicated documentation MCPs & code repositories**: Query dedicated documentation MCPs (such as `gemini-api-docs`) directly when applicable. Use lazy `github` MCP only for inspecting specific GitHub Issues, PRs, or source files; keep general overviews on `exa`.
- **Interactive pages, heavy JS rendering, or authenticated views**: Delegate to the `browser` subagent.
- **Graceful rate-limit / timeout fallback**: If `exa` errors or hits rate limits, switch immediately to built-in `search_web` (for quick single lookups) or an optional user-configured fallback search/fetch CLI or MCP if available; do not repeatedly retry the failing channel.

## 2. Truncation Guard (~4KB Ceiling) & Timely Convergence

- For single-point checks with `web_search_exa`, prefer `numResults: 3`. If highlights already provide clear primary facts and a direct URL, answer directly without fetching full pages.
- For `web_fetch_exa`, prefer a single URL with `maxCharacters: 3000`; fetch additional passages only when key clauses are missing.
- Stop once primary evidence sufficient to answer the core question has been collected (typically 1–2 rounds). Do not run extra verification rounds for minor peripheral fields; for complex multi-source investigations, distinguish primary sources from secondary summaries.
