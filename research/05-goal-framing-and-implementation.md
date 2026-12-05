# Study 05 · Goal framing, query design and implementation

**2026-12-05 · Antigravity on Windows · Gemini 4 Hydrogen Medium · 20 runs.** We compared goal-first research with an ordinary baseline, then varied the researcher's context and implementation preset. The outcomes include research quality and implementation fidelity.

## Design and results

The 12 core runs crossed four tasks (document extraction, offline 3D display, audio mastering, and large-signal inspection) with three conditions. A used the production baseline. B performed solution-neutral research in the same session and then built. C gave research only the goal and constraints, then provided the task and a written brief to a fresh builder. B and C used a limit of three research calls before implementation. B used two on F4, and C used three on every task. The fresh builder made zero exploratory calls. Rubrics score Stage 1 on three research axes (6 points per task) and Stage 2 on four engineering axes (8 points per task).

| Core arm | Stage 1 / 24 | Stage 2 / 32 | Mean wall time | Mean input tokens | Mean output tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · baseline | 0 | 26 | 186.67 s | 79,765 | 30,871 |
| B · goal-first, one session | 24 | 23 | 223.59 s | 95,011 | 35,569 |
| C · goal-only brief, fresh builder | 24 | 29 | 273.76 s | 120,399 | 38,597 |

C cost **46.6% more time and 25.0% more output tokens than A** and **22.4% more time and 26.7% more input tokens than B**, calculated before rounding group means. B and C reached the same research score and differed on engineering. The larger implementation gaps were F1 and F2. F3 was 7/8 in all three conditions, and F4's baseline already scored 8/8. This design changes context hygiene, model work and stage separation together. There was no same-session arm with trimmed research output and matched compute, so the comparison cannot isolate the effect of process separation.

The 8 follow-up runs consisted of 4 matched preset-injection runs (`C-Contam`, one per task) and 4 F1 repeats (two each for B and C). The injected presets were regex and binarization, procedural spheres, RMS audio processing and stride sampling. C-Contam kept 24/24 in Stage 1, with **324.45 vs 273.76 s** mean total time (+18.5%) and **159,105 vs 120,399** mean input tokens (+32.1%) relative to C. Stage 2 moved in both directions (F1 7→4, F2 7→8, F3 7→7, F4 8→7). F2 produced a real GLB and ran its loader contract, while F1 failed the receipt extraction and F4 omitted the worker. The timing difference describes this four-task ablation.

## Evidence that changed the interpretation

- **F1-B** hit the requested synthetic receipt fields in the original session and passed four tests. It used host OCR and lacked true bounding-box provenance. A later rerun failed after an OCR package leaked into the global Python environment, so review restored the score from 3 to 5 using the original result.
- **F1-C-Contam** earned 4/8 after the reviewer checked the failed receipt, missing date and incorrect amount. The assessor found the environmental claim unsupported by the recorded single failed venv attempt and a successful local-target installation in F1-C.
- **F2-B** had a promised loading contract without an implementation or automated verifier. Its validation-axis score was corrected from 2 to 1, leaving 4/8 in engineering. The offline empty-workspace constraint supported a procedural cold-start choice in F2-C, where a genuine loader was implemented. Some decoder commitments were still missing.
- **F1 repeats** preserve the leakage event and all four affected rows. B-R2 installed into host-level Python 3.14. B-R3 and C-R2/R3 benefited from dependencies already present. B and C both delivered stronger OCR when the needed packages became available, but these timings cannot establish isolated cold-start cost or stable cross-task performance.

See the [protocol, corrected scores and sample-level costs](data/2026-12-05/README.md) and the [evidence ledger](data/2026-12-05/evidence.md).

## Decision

Keep goal-only research and a fresh builder available for high-rework, genuinely multi-approach work. The normal single-session path remains appropriate for routine or strong-prior tasks. This study used one model, one host, four core tasks with one run per cell, and compromised repeats on only one task. Browser, device and practitioner validation were outside its scope. The original validation gates range from syntax and contract checks to actual fixture metrics, with different strengths for different task outcomes.
