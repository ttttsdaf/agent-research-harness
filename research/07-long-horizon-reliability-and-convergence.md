# Study 07: Long-Horizon Convergence Pilot & Reliability Calibration

> **Evidence Tier**: **Paused Isolated Pilot (`n=1`/arm, no human blind review) + Literature & Source-Code Audit (Dec 4–5, 2026)**. Do not extrapolate pilot counts as statistically significant universal laws.

---

## 1. Source-Code Audit of Open-Source Long-Horizon Harnesses (6 Repositories + 1 Paper)

Before building any new orchestration loop, we shallow-cloned and audited 6 public long-horizon agent repositories at pinned commits (Dec 4–5, 2026) plus 1 formal convergence study (`arXiv:2605.23574`):

| Candidate (Pinned Version) | Key Source-Level Findings & Verified Evidence | Takeaway |
| :--- | :--- | :--- |
| [`AMAP-ML/LongHorizon-Harness`](https://github.com/AMAP-ML/LongHorizon-Harness/tree/04d77b24e6d339efa2f96bf6d081c5b6089ed0c6) (`04d77b2`) | No dynamic mid-run course correction; hard POSIX dependencies (`O_NOFOLLOW` + `fcntl` in [`manager.py#L2409-L2430`](https://github.com/AMAP-ML/LongHorizon-Harness/blob/04d77b24e6d339efa2f96bf6d081c5b6089ed0c6/src/lh_harness/manager.py#L2409-L2430) and [`supervisor/service.py#L173-L181`](https://github.com/AMAP-ML/LongHorizon-Harness/blob/04d77b24e6d339efa2f96bf6d081c5b6089ed0c6/src/lh_harness/supervisor/service.py#L173-L181)) block native Windows; hardcoded `"verifier_workspace_restored": False` ([`claude_permissions.py#L183`](https://github.com/AMAP-ML/LongHorizon-Harness/blob/04d77b24e6d339efa2f96bf6d081c5b6089ed0c6/src/lh_harness/adapters/claude_permissions.py#L183)); unit tests rely heavily on mocks. | Reject as Windows runtime dependency. |
| [`anthropics/cwc-long-running-agents`](https://github.com/anthropics/cwc-long-running-agents/tree/ad107a974bced5244f74dd283dbf2bfd3baee3a1) (`ad107a9`) | Educational event demo ([`README.md#L19`](https://github.com/anthropics/cwc-long-running-agents/blob/ad107a974bced5244f74dd283dbf2bfd3baee3a1/README.md#L19)); hook comment explicitly discloses `Write/Edit` gate can be bypassed via `Bash sed/jq` ([`verify-gate.sh#L9`](https://github.com/anthropics/cwc-long-running-agents/blob/ad107a974bced5244f74dd283dbf2bfd3baee3a1/claude-code-config/.claude/hooks/verify-gate.sh#L9)); [`evaluator.md#L4`](https://github.com/anthropics/cwc-long-running-agents/blob/ad107a974bced5244f74dd283dbf2bfd3baee3a1/claude-code-config/.claude/agents/evaluator.md#L4) retains `Bash`. | Not a production safety boundary. |
| [`headcrabz/horizonX`](https://github.com/headcrabz/horizonX/tree/2f003398ad55e1c97e6b429a3fa77f75963dbfc0) (`2f00339`) | Hot-diagnostic injection defaults to `False` on base/built-in agents ([`agents/base.py#L68`](https://github.com/headcrabz/horizonX/blob/2f003398ad55e1c97e6b429a3fa77f75963dbfc0/horizonx/agents/base.py#L68), gated at [`attempt_executor.py#L224`](https://github.com/headcrabz/horizonX/blob/2f003398ad55e1c97e6b429a3fa77f75963dbfc0/horizonx/core/attempt_executor.py#L224)); spin-action override in [`runtime.py#L714-L720`](https://github.com/headcrabz/horizonX/blob/2f003398ad55e1c97e6b429a3fa77f75963dbfc0/horizonx/core/runtime.py#L714-L720); [`summarizer.py#L100-L112`](https://github.com/headcrabz/horizonX/blob/2f003398ad55e1c97e6b429a3fa77f75963dbfc0/horizonx/core/summarizer.py#L100-L112) writes top-level keys into `goals.json`. | Avoid fragile multi-agent state files. |
| [`sagar-aps/ralph-harness`](https://github.com/sagar-aps/ralph-harness/tree/ac7b15a367a2b23fd65b417281351717a4a50a97) (`ac7b15a`) | Hard POSIX / `flock` dependency ([`batch-loop.sh#L70`](https://github.com/sagar-aps/ralph-harness/blob/ac7b15a367a2b23fd65b417281351717a4a50a97/.agents/ralph/batch-loop.sh#L70), [`loop.sh#L471`](https://github.com/sagar-aps/ralph-harness/blob/ac7b15a367a2b23fd65b417281351717a4a50a97/.agents/ralph/loop.sh#L471)). | Not portable to native Windows. |
| [`hyspacex/harness-cli`](https://github.com/hyspacex/harness-cli/tree/7762868fbdc3dda3d0f9e7b5bed48bc752ab53af) (`7762868`) | Author's own 22 analyzed runs in [`lab/results/model-compare-2026-06-10/ceremony-roi.md#L5-L13`](https://github.com/hyspacex/harness-cli/blob/7762868fbdc3dda3d0f9e7b5bed48bc752ab53af/lab/results/model-compare-2026-06-10/ceremony-roi.md#L5-L13) show high-ceremony multi-role planning drops first-pass rate by **-33 pt** (`+15.6` tasks/run). | Supports pruning ceremony over adding roles. |
| [`lenileiro/harness`](https://github.com/lenileiro/harness/tree/a0ca694555f951fbb93666393a730ef0788c1a2b) (`a0ca694`) | Author's 72+ runs in [`evals/EVAL.md`](https://github.com/lenileiro/harness/blob/a0ca694555f951fbb93666393a730ef0788c1a2b/evals/EVAL.md) show full defense chains perform flat or worse on simple tasks (`--profile minimal` recommended). | Complexity should be opt-in, not default. |
| [`arXiv:2605.23574`](https://arxiv.org/abs/2605.23574) (*Push Your Agent*, 2026-05) | Relies on online unit checkers (`StateQGP`/`UnitQGP`); stronger models can underperform weaker ones when checker overhead dominates (`gpt-5.4 + UnitQGP` 25% vs `gpt-4.1-mini` 50%). *(Note: the anonymous companion repository URL inspected during the Dec 4 audit was not preserved in the public archive and is therefore omitted rather than reconstructed.)* | Online checker overhead can invert model gains. |

*(A 7th repository, [`RUC-NLPIR/Awesome-Long-Horizon-Agents`](https://github.com/RUC-NLPIR/Awesome-Long-Horizon-Agents/tree/3e3715849d87ffad7abc1e5b38d9aa3b76853067) at `3e37158`, was also checked during the audit as a bibliography index only and is excluded from the 6 executable-harness count.)*

---

## 2. Isolated Four-Arm Convergence Pilot (Paused, `n=1`)

We ran a two-task, four-arm pilot on Antigravity (Windows 11) testing: (A) baseline, (B) mechanical probe loop, (C) independent visual+diff Critic, and (D) adaptive route-switch trigger. The pilot was **intentionally paused** before completing Task 1 Arm D or human blind visual judging:

1. **Deterministic runtime probes beat blind iteration on truncation**: Arm B (`mechanical loop`) lifted Task 1 from `0/9` (timeout truncation) to `9/9`, yet still passed a subtle "pause broken" false-completion (`8/9`) on Task 2.
2. **Independent Critic finds real UX/logic bugs at >2× token cost**: Arm C caught an invisible-drawer `:visible` focus escape and inverted harmonic polarity, but exceeded `2×` cost and struggled to converge within 2–3 fix rounds (`425k+` tokens on Task 1).
3. **Stronger base models self-correct without extra scaffolding**: On Task 2, the baseline model (`carbon-medium`) autonomously refactored a 200-div DOM layout into Canvas2D (`9/9`).
4. **Triggering a control mechanism ≠ closing the goal gap**: Arm D fired `route_switch` at Round 3 and produced a clean architecture decision doc, yet exhausted budget on documentation and terminated with incomplete code migration (`8/9`).

**Practical synthesis (Engineering Practice, not a universal law)**: Prefer **strong native model + project-level deterministic runtime probe (e.g., headless browser/state probe with staleness guards) + on-demand clean-context changes-based Critic (capped at 2–3 rounds)** over stateful multi-role DAG harnesses or global Stop hooks.

---

## 3. Five-Layer Reliability Model, Failure Couplings & Calibrated Judgments

Long-horizon autonomous engineering behaves as a **Joint Cognitive System** across five tightly coupled layers rather than a linear prompt pipeline:

```mermaid
flowchart LR
    H["1. Human-AI Joint Cognition<br/>(Goal Co-Evolution · VoI · Calibrated Trust)"] <-->|"Reframing / Counterexamples"| C["2. Cognition & Representation<br/>(Premise Check · Context Hygiene · Knowledge GC)"]
    C -->|"Route Selection"| D["3. Decision & Convergence<br/>(Triage · Stopping · Analogy: Windup)"]
    D -->|"Stateful Execution"| E["4. Execution, Isolation & Persistence<br/>(Venv != OS Sandbox · Locks · Recovery)"]
    E -->|"Diffs / Real Probes"| V["5. Verification & Evolution Governance<br/>(Verification != Validation · Static Hygiene · Clean Critic)"]
    V -->|"Objective Evidence"| D
    V -->|"High-SNR Summary"| H
    E -.->|"Indirect Injection / State Split"| C
    V -.->|"Proxy Metric Gaming / Goodhart"| C
```

**Six Primary Failure Couplings** (synthesized from Studies 01–07 and primary literature):
1. **Representation Anchoring × Query Framing Lock × Action Bias** (`FIXEDBENCH`, Study 04–05): unverified initial premises lock search queries inside the wrong paradigm or trigger unnecessary edits.
2. **Context Rot × Impasse Spinning × Long-Horizon Drift** (`IFScale`, `ImpasseBench`, Menon et al. `arXiv:2603.03258`): stale context distorts the agent's process model. *(Research analogy only: control-theory `Anti-Windup` offers a useful lens for freezing failed reflection loops during blocks, but is **not** an empirically validated orchestrator mechanism.)*
3. **Non-Determinism × Concurrency Contention × Persistence Boundaries** (`τ-bench` `pass^k`, KTH `arXiv:2602.07150`): session resume does not equal external-state recovery or idempotent side-effect handling.
4. **Privilege Isolation × Instruction-Hierarchy Conflict (Independent Security Domain)** (OpenAI Long-Horizon Safety 2026-07): indirect prompt injection and untrusted install hooks (`setup.py`/`postinstall`) require OS/container sandboxing, not prose rules or directory `.venv` isolation.
5. **Efficiency Drift × Proxy-Metric Gaming × Tool-Boundary Misjudgment** (Rasmussen 1997, `ImpossibleBench` `54%–76%`, `RHB` ICML 2026): agents silently downgrade or weaken tests under difficulty pressure; static/headless checks guard hygiene and basic runtime health, not domain architecture or business Validation.
6. **Human Supervision Fatigue × Dual Code/Knowledge Entropy** (Bainbridge 1983, Parasuraman & Manzey 2010, GitClear 2025/2026): per-action approval causes rubber-stamping, while long runs accumulate both code duplication (`+81%`) and stale docs/links.

### Five Calibrated Reliability Judgments (Dec 5, 2026)

Synthesizing Studies 01–07 with primary external literature ([`FreeHand`](https://github.com/microsoft/FreeHand), [Shah & Kathrotia 2026](https://doi.org/10.48550/arxiv.2611.22299), [`MAST` NeurIPS 2025](https://arxiv.org/abs/2503.13657), [`METR Time Horizons`](https://metr.org/blog/2026-01-29-time-horizon-1-1/), [`τ-bench`](https://arxiv.org/abs/2406.12045), [`Anthropic Autonomy` 2026-02](https://www.anthropic.com/research/measuring-agent-autonomy), [OpenAI Harness Engineering](https://openai.com/index/harness-engineering/) & [Safety](https://openai.com/index/safety-alignment-long-horizon-models/)):

1. **Conditional Inverted-U Scaffolding Hypothesis**: Always-on capability maps (`+43.2%` latency), unconditional upfront exploration (`+47%–56%`), and high-ceremony planning (`-33 pt`) produce net negative ROI on the tested models. However, scaffold payoff shifts with **model generation, task parallelizability, domain familiarity, and host enforcement** (code-level gates outperform prose rules). Re-evaluate and prune scaffolding as models improve.
2. **Distinguish Run Count, Validity, Cross-Model Generalization, and Business ROI**: The `226` runs in Studies 01–06 are cumulative across 6 distinct protocols (some cells `n=1–2`, concentrated on Antigravity + Gemini 4 Hydrogen/Flash + Windows 11). Do not extrapolate them as cross-model universal laws for Claude or Codex GPT without paired verification.
3. **Hard Boundaries of Static Gates & Control-Theory Analogies**: Static and mutation tools (`Semgrep`, `Knip`, `Vulture`, `jscpd`, `mutmut`) guard code hygiene and shallow assertions, **not domain architecture or product taste**. Control-theory mappings (e.g., `Anti-Windup` during blocked retries) remain heuristic analogies rather than empirically validated orchestrator modules.
4. **Human-AI Collaboration as Joint Cognitive Evolution**: Avoid rigid autonomy-level tables or mandatory approval checkpoints (which induce rubber-stamping and automation bias). Regulate human involvement dynamically by **capability gap, reversibility/risk, Value of Information (VoI), and rework/supervision cost**.
5. **Keep Security Isolation as an Independent Track**: Directory-level dependency isolation (`.venv`/`.deps`) is **not** an OS/container security sandbox. Indirect prompt injection and untrusted `setup.py`/`postinstall` execution require dedicated threat modeling and OS/container isolation, separate from cognitive or code-review guidance.

---

## 4. Open Research Directions (Deferred Until Real Trigger Conditions)

1. **Cross-model / cross-host generalization** (6–12 paired tasks when changing shared rules or migrating primary hosts).
2. **Eval-to-business validity** (comparing automated gates against real human acceptance and rework on production projects).
3. **Human supervision burden** (tracking active human review/takeover minutes alongside defect escape rate).
4. **OS/container execution sandboxing & indirect prompt injection** (independent security track).
