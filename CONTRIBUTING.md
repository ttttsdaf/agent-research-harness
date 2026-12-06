# Contributing to Agent Research Harness

This repository is an **evidence-driven agent engineering research archive and lightweight reliability library**. Contributions are welcome when they improve factual accuracy, reproducibility, or bounded reusable utilities without inflating maintenance tax.

## What We Welcome

1. **Research corrections & replication reports**
   - Report calculation discrepancies, broken links, missing provenance, or independent replications on other hosts/models via GitHub Issues or PRs.
   - **Corrections policy**: Never silently overwrite historical run rows in `research/data/`. Preserve original records and add explicit flags or dated correction notes (see [`research/data/2026-12-05/evidence.md`](research/data/2026-12-05/evidence.md)).
2. **Scoped improvements to portable skills, tools, evals, or adapters**
   - Keep changes minimal, host-agnostic where possible, and backed by deterministic offline unit tests.
   - Explicitly state what a tool or eval **does not** verify (e.g., Layer 1 static pre-filters ≠ OS/container sandboxes; L2 probes ≠ business Validation).
3. **Cross-host replications**
   - New host-specific rule/config adapters are accepted only when backed by controlled verification runs on that host (see [`docs/provenance-and-sanitization.md#5-why-cross-host-configs-are-deferred`](docs/provenance-and-sanitization.md#5-why-cross-host-configs-are-deferred)).

## What We Do Not Accept

- Heavy orchestration loops, background daemons, or speculative scaffolding without empirical evidence of net gain.
- Bundled third-party skills, copyrighted datasets, or external repo source code (link upstream repositories in [`docs/upstream-skills.md`](docs/upstream-skills.md) instead).
- Private paths, local session UUIDs, raw transcripts, credentials, or personal endpoints.

## Required Local Checks Before Opening a PR

Run all offline verification suites from the repository root and report exact commands and outcomes (distinguishing passed vs. skipped checks):

```bash
python research/data/2026-12-05/recompute.py
python -m unittest discover -s tools -v
python -m unittest discover -s adapters/codex -v
python -m unittest discover -s evals/engineering-review -v
python -m unittest discover -s scripts/tests -v
```

If you add or modify Markdown links, files in `skills/`, or repo entry points, also verify there are no broken relative links and keep [`llms.txt`](llms.txt) in sync when top-level paths change.
