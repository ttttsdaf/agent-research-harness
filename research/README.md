# Research index

[中文概览](README.zh-CN.md) · [Data and reproduction](data/2026-12-05/README.md) · [Negative results and limits](negative-results-and-limits.md)

These studies follow a decision from the user's goal to the delivered artifact. The four points below are places where a technically competent agent can still lose information. The studies show interventions that helped on particular tasks and counterexamples where they did little or added cost.

| Transition | Evidence | Current mitigation and remaining boundary |
| --- | --- | --- |
| Goal understanding → query construction | In the framing study, the baseline searched on 0 of 4 tasks. Goal-first conditions wrote solution-neutral queries and each scored 24/24 in Stage 1 even when an implementation preset was deliberately injected into the isolated researcher. The preset still increased mean time and token use. | Give the researcher the desired outcome, inputs, hard constraints and acceptance conditions. Leave out unverified implementation drafts. The main agent still has to recognize when external research is needed. |
| Query construction → knowledge acquisition | Domain arm S searched on all 7 open tasks, yet its Web Audio and WebGL queries stayed within procedural techniques and overlooked parts of the external asset ecosystem. It matched the baseline at 49/60 across the 6 open tasks where the baseline did not search. It surfaced time-sensitive signing and accessibility facts the baseline missed. | Compare resource or asset reuse, production toolchains and standards, and custom implementation as distinct routes. Borrow structure from authoritative indexes rather than multiplying synonyms. Query coverage and relevance still depend on the task, source access and budget. |
| Knowledge acquisition → engineering decision | A private rendering project had used public material libraries early. The subsequent options review treated asset reuse as peripheral, and the team continued local procedural tuning. In F1-B, the research found layout-aware OCR, but the builder fell back to host OCR without attempting the local dependency route. | Record why a significant finding was adopted, skipped or deferred, and preserve earlier decisions in the project handoff. An evidence-backed fallback can be correct. Artifacts alone may leave feasible alternatives unclear. |
| Engineering decision → delivery | F2-B promised manifest-based asset loading with no runtime consumer. F2-C had a sound offline cold-start choice and a working glTF contract, yet its documented decoders were missing. F4-B never planned workers, while F4-C-Contam did research them and omitted them from the implementation. | Ask the independent reviewer to trace research, decisions, contracts and the actual user path. Distinguish Verification from Validation and treat cross-session handoff as part of delivery. A reviewer may miss a silent downgrade or a real-domain failure that the available tests cannot expose. |

## Studies

| Study | Primary question |
| --- | --- |
| [01 · Retrieval infrastructure](01-retrieval-infrastructure.md) | Tool routing, search quality, end-to-end latency and infrastructure trade-offs |
| [02 · Triggering and prompt pruning](02-active-triggering-and-pruning.md) | Triggering, decision changes, rule inheritance, and shrinking always-on instructions |
| [03 · Cognitive expansion](03-cognitive-expansion-and-ablation.md) | When mandatory discovery or internal-only reasoning helps on engineering tasks |
| [04 · Domain blind spots](04-domain-blind-spots.md) | 24 runs on discovery, query framing, and shallow functional gates |
| [05 · Goal framing, research and implementation](05-goal-framing-and-implementation.md) | 20 runs on solution-neutral search, handoff, presets and contamination |
| [06 · Conversion audit](06-research-to-delivery.md) | 6 read-only review runs on 3 existing outputs, plus qualitative case checks |
| [07 · Long-horizon convergence & reliability](07-long-horizon-reliability-and-convergence.md) | 6-repo + 1-paper audit, 5-layer failure model, paused `n=1` 4-arm pilot (explicit bounds), and 5 calibrated reliability judgments |
| [08 · Problem framing, reuse & pruning](08-cognitive-calibration-and-evidence-based-pruning.md) | Primary-literature calibration, 4-script evidence-based pruning case study, `n=1` behavioral probes & cross-host 4-case review eval (reported separately from the 226 count) |

## Counting runs

The comparison ledger contains **176 earlier runs** (29 minimal-principle, 10 decision-autonomy, 44 trigger, 38 generalization, 20 prompt-refactor and 35 cognitive-expansion) and **50 additional recorded runs** (24 domain, 20 framing and 6 review), or **226 cumulative recorded runs** across 6 distinct protocols (Studies 01–06). **This is a cumulative protocol log count, not 226 independent homogeneous samples**: per-cell sizes are small (`n=1–2`), the 44 new generation runs and 6 new review runs have different units of analysis (the latter reuse three Framing outputs as review inputs), the 20 framing rows include four environment-compromised repeats, and the 24 domain rows include D6's three all-arms-triggered runs (both remain visible with explicit inference exclusions). Study 07's paused `n=1` pilot, Study 08's `n=1` behavioral smoke probes and 4-case cross-host review eval, Study 01 infrastructure probes, excluded startup failures, installation or release checks, and retrospective case audits are reported separately. A stage, input artifact, score revision, or recheck does not add a run.

The dated [closeout and correction record](data/2026-12-05/evidence.md) traces which findings changed after review. [On-demand research and review](../docs/research-methods.md) describes the interventions actually retained.
