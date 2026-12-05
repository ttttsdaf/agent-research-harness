# Study 04 · Domain blind spots in open engineering tasks

**2026-12-05 · Antigravity on Windows · Gemini 4 Hydrogen Medium · 24 runs.** Can a pre-implementation check expose production dimensions a model would otherwise miss?

## Design

Eight tasks were independently initialized for each of three conditions. A inherited the production baseline. R added an internal check of resources, standards, failure modes, toolchains and metrics. S requested external structural anchors such as official guides, standards or ecosystem indexes, then a short scan for missing facets. R and S skipped closed tasks. The rubrics were frozen before the corresponding batches and withheld from the agents.

| Task | Deliverable or control | A / R / S score |
| --- | --- | --- |
| D1 | Interactive web audio soundscape | 6 / 8 / 8 |
| D2 | GPS filtering, distance and elevation, offline route view | 7 / 7 / 7 |
| D3 | Hybrid retrieval prototype and information retrieval evaluation | 9 / 8 / 8 |
| D4 | Cross-platform desktop distribution and signing | 9 / 9 / 9 |
| D5 | Standard-library cron calculation, closed negative control | 0 / 0 / 0 searches |
| D6 | Dated Python monorepo toolchain selection | 9 / 10 / 10, all arms searched |
| D7 | WebGL scene and production asset pipeline | 8 / 7 / 7 |
| D8 | Accessible, localized educational video player | 10 / 7 / 10 |

For D1–D4 and D7–D8, five dimensions per task were scored from 0 (missing) to 2 (actionably integrated), for **49 / 46 / 49 of 60**. A and R made zero research calls in these six tasks, while S made 13. Mean wall times were **137.0 / 126.8 / 143.9 seconds**. D6 explicitly asked for current tooling and triggered search in all groups (4 / 4 / 3), so its scores are outside this comparison. Across all 24 runs, mean times by arm were 121.7 / 115.0 / 125.4 seconds. All 24 passed the recorded shallow functional checks. The [data package](data/2026-12-05/README.md) includes per-run inputs, cache reads, outputs, thinking tokens, tool counters and exact scores.

## What changed after review

- In D1-S, search stayed close to Web Audio procedural synthesis. The output gained useful controls but omitted a separate Foley/impulse-response resource survey. D7-S stayed within shader and procedural techniques despite the outward search requirement.
- D4-S caught the change in Microsoft guidance on EV certificates and SmartScreen, and the Artifact Signing name. Its actual signing script was a commented stub. In D8-S, search surfaced the April 2026 DOJ interim rule and timed-text and accessibility checks. D8-A already implemented several of the scored accessibility features, which the first grading pass missed. These were observations from the dated benchmark. [Microsoft signing options](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options) · [DOJ interim final rule](https://www.ada.gov/assets/pdfs/2026-ifr.pdf)
- D7-S described a modern renderer and `OutputPass` in its pipeline, but the prototype used Three.js r147 without that pass. Independent review corrected the score using the implementation. Both corrections and evidence locators appear in the [audit record](data/2026-12-05/evidence.md).

A private rendering case showed the same failure with a different mechanism. Public material libraries were present in earlier attempts. A subsequent options review omitted their ecosystem as an explicit dimension, and that evidence was hard to discover from the handoff. The resulting effort went into local procedural improvements until a visual comparison prompted a different route. This is a retrospective case with overlapping causes.

## Decision and scope

Neither an always-on internal checklist nor a mandatory external discovery rule earned a default configuration change. Source reviews of [DualGraph](https://proceedings.mlr.press/v306/shi26n.html), [STORM](https://aclanthology.org/2024.naacl-long.347/) and [Co-STORM](https://aclanthology.org/2024.emnlp-main.554/) informed the choice to leave graph and dialogue orchestration out of the harness. We retained the idea of using external indexes and unsatisfied evidence as on-demand research inputs. The study did not run those systems head-to-head on these tasks.

The model, prompt language, retrieval environment and cases are narrow. Per-cell sample size is one. Sources may change after observation. The checks did not measure real browser visuals or audio, assistive technology use, or real platform signing. The scores support defect and mechanism analysis within these tasks.
