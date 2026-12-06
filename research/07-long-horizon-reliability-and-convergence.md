# Study 07: Long-Horizon Convergence Pilot & Reliability Calibration

> **Evidence Tier**: **Paused Isolated Pilot (`n=1`/arm, no human blind review) + Literature & Source-Code Audit (Dec 4–5, 2026)**. Do not extrapolate pilot counts as statistically significant universal laws.

---

## 1. Source-Code Audit of Open-Source Long-Horizon Harnesses (6 Repositories + 1 Paper)

Before building any new orchestration loop, we audited 6 public long-horizon agent repositories and 1 formal convergence study (`arXiv:2605.23574`):

| Candidate | Key Source-Level Findings | Takeaway |
| :--- | :--- | :--- |
| `LongHorizon-Harness` | No dynamic mid-run course correction; hard POSIX dependencies (`O_NOFOLLOW`/`fcntl`) block native Windows; unit tests rely heavily on mocks. | Reject as Windows runtime dependency. |
| `cwc-long-running-agents` | Educational demo; shell commands can bypass declared hooks. | Not a production safety boundary. |
| `horizonX` | Hot-diagnostic injection path is unreachable dead code; summarizer overwrites `goals.json`. | Avoid fragile multi-agent state files. |
| `ralph-harness` | Hard POSIX/`flock` dependency. | Not portable to native Windows. |
| `harness-cli` | Author's own 22+ runs show high-ceremony multi-role planning drops first-pass rate by **-33 pt**. | Supports pruning ceremony over adding roles. |
| `lenileiro/harness` | Author's 72+ runs show full defense chains perform flat or worse on simple tasks (`--profile minimal` recommended). | Complexity should be opt-in, not default. |
| `arXiv:2605.23574` | Relies on online unit checkers; stronger models can underperform weaker ones when checker overhead dominates (`gpt-5.4 + UnitQGP` 25% vs `gpt-4.1-mini` 50%). | Online checker overhead can invert model gains. |

---

## 2. Isolated Four-Arm Convergence Pilot (Paused, `n=1`)

We ran a two-task, four-arm pilot on Antigravity (Windows 11) testing: (A) baseline, (B) mechanical probe loop, (C) independent visual+diff Critic, and (D) adaptive route-switch trigger. The pilot was **intentionally paused** before completing Task 1 Arm D or human blind visual judging:

1. **Deterministic runtime probes beat blind iteration on truncation**: Arm B (`mechanical loop`) lifted Task 1 from `0/9` (timeout truncation) to `9/9`, yet still passed a subtle "pause broken" false-completion (`8/9`) on Task 2.
2. **Independent Critic finds real UX/logic bugs at >2× token cost**: Arm C caught an invisible-drawer `:visible` focus escape and inverted harmonic polarity, but exceeded `2×` cost and struggled to converge within 2–3 fix rounds (`425k+` tokens on Task 1).
3. **Stronger base models self-correct without extra scaffolding**: On Task 2, the baseline model (`carbon-medium`) autonomously refactored a 200-div DOM layout into Canvas2D (`9/9`).
4. **Triggering a control mechanism ≠ closing the goal gap**: Arm D fired `route_switch` at Round 3 and produced a clean architecture decision doc, yet exhausted budget on documentation and terminated with incomplete code migration (`8/9`).

**Practical synthesis (Engineering Practice, not a universal law)**: Prefer **strong native model + project-level deterministic runtime probe (e.g., headless browser/state probe with staleness guards) + on-demand clean-context changes-based Critic (capped at 2–3 rounds)** over stateful multi-role DAG harnesses or global Stop hooks.

---

## 3. Five Calibrated Reliability Judgments (Dec 5, 2026)

Synthesizing Studies 01–07 with primary external literature (`FreeHand`, `Shah & Kathrotia 2026`, `MAST` NeurIPS 2025, `METR Time Horizons`, `τ-bench`, `Anthropic Autonomy` 2026-02, `OpenAI Harness Engineering & Safety` 2026):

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
