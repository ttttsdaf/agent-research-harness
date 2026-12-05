# 2026-12-05 data and reproduction

[Research index and counting rules](../../README.md) · [Evidence, review corrections and closeout](evidence.md)

## Files

| Study | Run records | Scoring and design |
| --- | --- | --- |
| Domain blind spots, 24 | [domain-runs.json](domain-runs.json) | [D1–D5 frozen rubric](domain-rubric.json), [D6–D8 frozen rubric](domain-rubric-d6-d8.json), [post-review scores](domain-scores.json) |
| Goal framing and implementation, 20 | [framing-runs.json](framing-runs.json) | [Frozen rubric](framing-rubric.json), [post-review scores](framing-scores.json) |
| Review comparison, 6 | [conversion-runs.json](conversion-runs.json) | [Baseline and experimental prompt change](protocol.json), [paired observations](evidence.md#reviewer-comparison) |

[Protocol](protocol.json) contains the original Chinese task prompts, goals and builder requirements, experimental condition overlays, and four deliberate initial presets. Its review section preserves the pre-change prompt and the tested increment. The installed reviewer wording represents the final production decision and is separately versioned in the install directories. Experimental text stays outside those directories.

Run IDs use the task and arm. In the framing metrics, `batch` identifies the 12-run core and eight follow-ups, and `flags` identifies preset interventions and environment exclusions. Each two-stage row counts once. Its nested `stage1` and `stage2` entries preserve measured component costs. Time is in seconds. Token fields reproduce the host's input, cache-read, output and thinking counters where recorded. They are different categories of telemetry, and a sum need not correspond to billing. `rc` and tool counters are omitted where the source did not contain them. Gate labels describe the checks recorded in the experiment. For F1-B, the captured later gate is explicitly marked as an excluded rerun, while the [evidence record](evidence.md) preserves the original 4/4 outcome. `SUCCESS` is a host execution status, not a passing rubric or an accepted deliverable.

The release normalizes filenames and the internal rubric link. Numeric per-run telemetry and published post-review scores are retained. Full command streams, direct session identifiers, arbitrary search payloads, raw review dumps, unreviewed deliverables, and private locations are omitted. The few quoted query fragments and numeric fixture results in the reports are bounded observations taken from the experimental artifacts. The rubrics preserve their historical version labels and external references even where a fact or tool version could subsequently drift.

## Directly reproducible offline

From the repository root, run the standard-library recomputation. It checks row and score coverage and prints means, relative costs and score totals from the public data.

```bash
python research/data/2026-12-05/recompute.py
```

The D5-A negative-control output and original tests are in [fixtures/d5-a](fixtures/d5-a/). With Python 3.14, run `python -m unittest -v test_cron_next.py` from that directory. This rechecks the published code, while the zero-search claim comes from recorded telemetry.

The [D2 synthetic track](fixtures/d2-track.json) contains 180 generated points, with two high-HDOP outliers. The [D3 input corpus](fixtures/d3-corpus/) contains the original three synthetic sample documents. It is a fixture for the prototype, not a rerun of the 50,000-document target scale.

Generate the synthetic F3 audio and F4 binary signal from the original generator functions. The target directories must be new.

```bash
python research/data/2026-12-05/fixtures/generate_fixtures.py f3 ./f3-input
python research/data/2026-12-05/fixtures/generate_fixtures.py f4 ./f4-input
```

Reference SHA-256 values on the recorded Windows setup:

| Payload | SHA-256 |
| --- | --- |
| F3 `raw_episode.wav` | `415040ea4b82f3d1575062c62757762b8dbf01778306887e40264a846b649c89` |
| F4 `sample_signal.bin` | `2f20b8c4285717ec509c27750782f92db8341d7565c6d62b9fbd03dd9b344a4a` |

## Host-dependent reruns

The original runs used Windows Antigravity with `gemini-4-hydrogen-medium`, Chinese prompts and the production baseline of that date. Initialize a fresh workspace for each cell. Use separate disposable environments with isolated home and dependency directories for matched conditions. Keep evaluation rubrics outside the agent's input. A used no experiment overlay, R/S and B used their corresponding overlays, and C used a research-only workspace followed by a fresh builder workspace receiving the brief. Apply the deliberate preset only to C-Contam. See [Study 04](../../04-domain-blind-spots.md) and [Study 05](../../05-goal-framing-and-implementation.md) for design and budgets. The new public config is a later revision and is not a drop-in fixed experimental baseline.

F2 starts from an empty repository and targets static and offline operation. F1 depends on a Windows OCR/backend environment and fonts. The [rubric](framing-rubric.json) and [protocol](protocol.json) describe its three synthetic artifacts and ground truth; equivalent fixture regeneration can change OCR difficulty. The benchmark's exact F1 files and complete F1/F2 review input bundles are not bundled. Match tool budgets, language, dependency availability and model version before treating a new run as comparable. F3's original mastering verification needs FFmpeg or an equivalent documented measurement path. Browser timing and visual checks require representative browsers and hardware, and current policy questions require dated evidence. There is no safe one-command live runner in this release. Original scripts embedded local paths and had broader permissions as well as the documented environment leak.

## Historical evidence only

The private rendering case and associated handoff audit are available through the [redacted evidence record](evidence.md#historical-rendering-case). The public case shows which documents and observations support each step. It cannot independently reproduce visuals or performance on the original hardware. The six review rows reproduce the arithmetic and support inspection of the paired findings. Exact review behavior requires the original matched input snapshots and host conditions.
