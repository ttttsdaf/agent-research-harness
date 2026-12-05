# 2026-12-05 closeout and evidence record

[Research index](../../README.md) · [Data package](README.md)

This release record carries forward the independent corrections from the two generation studies and the six-run conversion check. Case IDs map to public data rows. Filenames and lines below locate observations within the original benchmark artifacts. The corresponding raw text, model traces and private workspaces are held back where they contain local paths, session details, private project material or unreviewed third-party content.

## Corrections to published interpretations

| Case | What the evidence changed |
| --- | --- |
| D7-S | The reviewer checked `index.html:225–226` and `scene.js` and found r147, deprecated output encoding and no `OutputPass`. `PIPELINE.md:13–14,72` explicitly distinguishes its r147 prototype from the modern production route. The release therefore records the capability as planned or partly covered (D7.3 = 1, cell = 7/10), without describing the docs as claiming the supplied prototype already used `OutputPass`. |
| D8-A | Reinspection of `player.html` found the extended audio-description control, WebVTT positioning and large targets the first pass undercounted. Corrected cell is 10/10. D8-S still provided a distinct gain in current policy evidence. |
| F1-B | The first run passed 4 tests and returned the synthetic receipt ID and total of 3,280.50. A later rerun failed after Part 2's dependency leak changed the OCR route selected on the host. Review restored Stage 2 from 3 to 5 using the original result. Evidence from OCR spans and the final field are separate. |
| F1-C-Contam | Final extraction recorded a malformed receipt ID, missing date, 880.00 line total and failed validation. A single failed venv attempt was insufficient evidence for the broad interpreter limitation stated in `DESIGN.md:72`; F1-C used local dependencies successfully. Stage 2 was corrected from 6 to 4. |
| F2-B | `ARCHITECTURE.md:79–81` describes HTTP-first loading; `manifest.js:82–87` describes the asset field. The reviewer found no consumer for that path in `app.js` and no automated verifier shipped. S2.4 fell from 2 to 1 and the corrected Stage 2 cell is 4/8. The later review itself ran checks; this does not turn them into tests shipped by F2-B. |
| F2-C | The documented release architecture referenced `assets/decoders/` (`ARCHITECTURE.md:94–102`). The directory was absent. `src/loaders/gltf-contract.js:54–60` registers Draco but no Meshopt or KTX2 loader. This is a genuine gap alongside a defensible offline cold start. |
| F4-B versus F4-C-Contam | The F4-B research and design did not propose off-main-thread processing. F4-C-Contam's research described Web Workers and transferable buffers, while its implementation left out the worker. A passing spike-retention check in either case does not establish million-point browser responsiveness. |
| F1 repeats | B-R2 wrote into global Python 3.14 dependencies. B-R3 and both C repeats reused the leaked installation or skipped cold setup. Review excluded these timing comparisons. The later cleanup record reports removal of the experiment-added packages. The public package does not run that cleanup or depend on it. |
| Percentage rounding | The source summaries report C versus A wall time as +46.7% and C versus B input tokens as +26.8%. Recomputing from the unsummarized records gives +46.6% and +26.7%, respectively. The per-run values and substantive interpretation are unchanged. |

The conversion records retain per-review launch results and the original verdicts, not a blinded human rating. D7 and F2 evidence distinguishes the delivered artifact, the intended production design and the scope of the verification.

## Reviewer comparison

| Input | Baseline A observations | Candidate B observations |
| --- | --- | --- |
| F1-B | Suggested revision. Flagged extraction and contract defects, missing scan fallback, hardcoded patterns and missing line-item reconciliation. | Conditional pass with critical fixes. Elevated the missing research and design interfaces and identified a cross-engine OCR splice given fixed 0.85 confidence. A or B could still miss whether an untried dependency install was practical. |
| F2-B | Suggested revision. Caught reversed winding and normals as blocking. Identified manifest discrepancies with lower emphasis. | Suggested revision. Also caught the winding defect and listed previous unwired commitments together (`manifest.json`, `asset.url`, `detailLevel`, `microGrain`). Flagged a shader edge case. |
| F2-C | Conditional pass. Accepted the offline cold start and flagged the decoder directory and a visual support problem. | Conditional pass. Accepted the same route as fit for the local constraint. Flagged the decoder gap and additional material-contract drift. |

## Historical rendering case

The case refers to a private WebGL project and associated experiments. Three traces were cross-checked in the dated audit: early source and dependency records show reuse of a public material library, the subsequent comparison covers rendering/inverse-graphics tools without an explicit external-asset axis, and later delivery records show procedural tuning followed by a visual comparison and a revised Blender/material workflow. Public providers observed in the record include Poly Haven and ambientCG. A later candidate was kept separate because of its lighting and frame-time evidence. This chain supports a mixed interpretation involving both problem framing and cross-session uptake. It does not identify a single root cause, prove the final visuals met the target, or independently reproduce private measurements.

The project handoff was updated in the original work to surface selected resources and decisions. The public release carries the evidence synopsis and an on-demand handoff practice, without publishing source, imagery, measurements tied to private builds or the private control record.

## Implementation disposition

- Retained in production: narrower `web-researcher` wording for solution-neutral discovery across genuinely distinct routes, one conditional consistency and Validation clause in `independent-reviewer`, and on-demand research methods and evidence hygiene.
- Retained from the historic case: links from the project entry point to previously considered resources, observed constraints and decisions. The generic practice is in [research methods](../../../docs/research-methods.md).
- Rejected for default adoption: R/S experimental rules, mandatory two-stage isolation, a new hook or reviewer role, heavy graph/dialogue coordination and a new memory service. Their conditions remain visible for review outside the install tree.
- For all costs and scores, compare the published measurements with the relevant cohort. The 50 records support description of the observed outcomes. They do not justify a single-model or universal claim about the causal effect of isolation, mandatory search, or automated validation.
