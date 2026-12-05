# Study 06 · Research-to-delivery conversion audit

**2026-12-05 · Antigravity on Windows · Gemini 4 Hydrogen Medium · 6 read-only review runs.** The audit returned to seven case groups and identified where existing research or design intent fell out of engineering decisions or delivery. The controlled portion reused three artifacts from Study 05.

## Cases and checks

| Case | Finding verified from the input artifacts |
| --- | --- |
| Private rendering project | Asset reuse had occurred, but an incomplete options comparison and missing handoff pointers favored further local tuning. Functional and frame checks passed while a separate visual review identified a material-quality gap. A different candidate stayed out of the baseline because of an evidenced lighting and frame-time trade-off. |
| F1-B | Research discussed layout-aware OCR. The implementation selected host OCR after checking existing packages with zero install attempts, while tests passed. The declared fallback and research interfaces were incompletely implemented. |
| F1-C-Contam | One venv failure led to a fallback and a claim about wider interpreter limitations. The delivered scan result failed its fixture objectives. |
| F2-B | Offline startup without downloaded assets was defensible. The declared manifest and asset URL had no runtime wiring, and a separate geometry winding problem affected display correctness. |
| F4-B and F4-C-Contam | B omitted worker-based design from both research and plan. C-Contam researched workers and left them out during implementation. Distinguishing the two changes where to intervene. |
| F2-C | Procedural cold start with a real glTF loader was a proportional choice. Missing decoder provisioning still contradicted the documented offline contract. |
| D7-S, D4-S and the private candidate | Modern color management was documented for a later release while the supplied prototype used an older renderer. The signing script contained a placeholder. The private candidate had affirmative evidence for its rejection from the default path. |

## Matched review comparison

Three snapshots (F1-B, F2-B, F2-C) were each audited using A, the earlier reviewer prompt, and B, the same prompt plus one research–decision–delivery check. The prompt bodies were injected into isolated single-session review workspaces. This tests guidance content under that harness. It does not exercise production subagent dispatch, host-to-host portability, or the final role wording verbatim.

| Measure | A mean | B mean | Change |
| --- | ---: | ---: | ---: |
| Wall time | 84.30 s | 62.23 s | −26.2% |
| Input tokens | 71,310 | 66,011 | −7.4% |
| Output tokens | 10,816 | 9,432 | −12.8% |

Both conditions could find real discrepancies. B gave a clearer account of the missing interfaces in F1-B and unwired fields in F2-B. Both identified the decoder gap in F2-C and accepted the reasonable offline cold-start choice. A single negative-control case gives only one observed opportunity to make that distinction per arm. The review verdicts are qualitative and no universal frozen severity rubric was recorded for this study. The [paired observations and raw run values](data/2026-12-05/evidence.md#reviewer-comparison) preserve competing findings and residual misses.

## Retained change

The production `independent-reviewer` gained one conditional checklist item. Trace findings through decisions, design contracts and actual artifacts. Verify reasons for downgrades. Distinguish **Verification** (conformance to the implementation contract) from **Validation** (fitness for the user's real objective in representative conditions). The final clause allows evidence-backed route changes and works through existing review entry points. There is no new always-on rule, hook, dedicated auditor or mandatory ADR process.

Subagent invocation remains a separate dependency. An after-the-fact reviewer may see neither an attempted install nor a false environment claim, and cannot reliably infer which alternatives would have worked on the host. Real output probes or a clear role handoff can supply the missing evidence. [MADR decision records](https://adr.github.io/madr/) · [NASA software engineering requirements](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=main) · [METR observed reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/)
