# Study 08: Problem Framing, Default Reuse Strategy & Evidence-Based Pruning

> **Evidence Tier**: **Primary Literature Synthesis + Real Engineering Pruning Case Study + Small-Sample Behavioral Smoke Probes (`n=1`/probe) + Cross-Host 4-Case Review Eval (Dec 6, 2026)**.
> **Explicit Non-Generalization Bounds**:
> - Single-task behavioral probes (`n=1`) do **not** establish universal effectiveness across domains or models.
> - Read-only planning reuse intent (`--mode plan`) does **not** guarantee actual code-level reuse during multi-file implementation.
> - Prompt-level cross-host review tests (`EVAL-01`–`EVAL-04`) do **not** validate cross-host long-horizon reliability.
> - Layer 1 static security pre-filters (`tools/security_gate.py`) do **not** provide OS/container runtime isolation.
> - Layer 2 headless runtime probes (`tools/web_runtime_probe.py`) passing does **not** prove business-goal Validation (`Verification ≠ Validation`).

---

## 1. Default Problem-Solving Strategy: Research & Reuse First, Custom Implementation Last

### 1.1 Primary Literature & Engineering Grounding

Prior prompt triggers that fired only when a user literally said *"I want to write X"* were too narrow to counter model DIY bias. Grounding our default strategy in established systems-engineering standards and 2023–2026 agent literature yields a sharper triage rule:

- **Systems Engineering Standards**: NASA **SWE-033** (*Acquisition vs. Development Assessment*), NASA **SWE-027** (*Use of Commercial, Government, and Legacy Software* — requiring suitability verification before adoption), and **CMMI DAR** (*Decision Analysis and Resolution* / Make–Buy–Reuse trade studies).
- **Agent Reuse Empirical Evidence**: **RepoReuse** (*Do Coding Agents Reuse Existing Code or Reinvent the Wheel?*, `arXiv:2609.35357`, 3,000 turns) demonstrates two distinct failure modes:
  1. *Exploration decay* on existing repository assets (`T1 -> T5` reuse drops `38–62 pp`);
  2. *Read-then-rewrite* on previously inspected code (`50.8%` duplication by `T5`), while **unit-test pass rates stay blind to wheel-reinvention**, and stuffing full source files into context paradoxically worsens duplication to `94.7%`.
- **Adaptive Retrieval Grounding**: **Self-RAG** (`arXiv:2310.11511`) and **Adaptive-RAG** (`arXiv:2403.14403`) support complexity-based triage: bypass retrieval on trivial, closed, low-risk tasks or explicit from-scratch constraints; default to reading workspace source + comparing 2–3 mature external solutions/standards before custom implementation on all other non-trivial tasks.

### 1.2 Real Engineering Case Study: Pruning 4 Custom Reliability Scripts After Mature-Tool Audit

During Dec 6 reliability engineering, an initial custom-built wave produced 4 standalone scripts (~1,300 lines with tests). Applying our own **Research & Reuse First** discipline triggered a primary-source audit of mature alternatives and resulted in **deleting 2 custom scripts (-892 lines net)** and **shrinking 2 into bounded thin glue**:

| Initial Custom Implementation | Mature-Tool & Empirical Audit Findings | Final Decision | Resulting Public Artifact / Replacement |
| :--- | :--- | :--- | :--- |
| **`anti_slop_gate.py`** (297 LOC + 97 LOC tests) | Official single-binary **`ruff 0.17.6`** covers silent `except` (`S110`/`BLE001`/`E722`), dead variables/imports (`F401`/`F841`), assertion bugs (`B011`/`F631`), and Bidi controls (`PLE2502`) in **38–50 ms** offline. Furthermore, upstream issue `Goldziher/poly#24` shows generic heuristics banning `NotImplementedError` or assert-free tests produce **80%–100% false positives**. | **Deleted & Replaced** | Official `ruff check --select S110,BLE001,E722,B011,B012,B015,F401,F631,F841,F901,PLE2502,PLW0129` |
| **`run_ledger.py`** (397 LOC + 110 LOC tests) | Zero active callers; suffered self-pollution when writing ledgers inside git repos and cross-command idempotency collisions. For single-machine workflows, native **`git status`/`diff`/`rev-parse`** + **`pytest --ff` / `--lf --lfnf=none` / `--sw`** already cover resumable state and regression tracking with zero custom code. | **Deleted & Retired** | Native `Git` + `pytest` flags (heavy engines like Temporal/Restate/DBOS deferred until multi-day/multi-host need) |
| **`web_runtime_probe.py`** (237 LOC) | Project-owned `@playwright/test` or `pytest-playwright` remains primary. However, temporary static/SPA prototypes lack a lightweight staleness-guarded check. Real-artifact testing confirmed it rejects post-probe edits via SHA-256 (`--verify-fresh`), **yet passed a known dead-contract fixture (`F2-B`)** whose fallback renderer drew a clean canvas without consuming its declared manifest. | **Shrunk to Bounded L2 Thin Glue** | [`tools/web_runtime_probe.py`](../tools/web_runtime_probe.py) (explicitly bounded: L2 runtime health ≠ business Validation) |
| **`security_gate.py`** (251 LOC) | Audited `snyk/agent-scan` (cloud upload), `guarddog` (Docker-only on Windows), and `pip-audit` (online). For zero-dependency offline Layer 1 pre-filtering of third-party Skills/repos on Windows/Linux/macOS, a small static scanner fills a real gap—hardened to scan `.py/.js/.ts/.jsx/.tsx/.mjs/.cjs` for Bidi Trojan-Source, `pyproject.toml` custom `backend-path`, `os.walk` pruning, and 2 MB cap. | **Shrunk to Layer 1 Pre-Filter** | [`tools/security_gate.py`](../tools/security_gate.py) (upgrade paths: `cisco-ai-defense/skill-scanner`, `osv-scanner --offline`; **never replaces OS/container sandboxing**) |

---

## 2. Problem Framing & Premise Verification Calibration

### 2.1 Why Reuse Alone Is Insufficient

Even when an agent reuses mature tools, solving the **wrong problem**—accepting a flawed bug attribution, executing a premature architecture (`Y`) without checking the real goal (`X`), or patching code for a bug that does not exist—still produces wasted work or regressions.

We synthesized primary literature across **Problem Setting** (Schön 1983), **Illusion of Explanatory Depth** (Rozenblit & Keil 2002; Fernbach et al. 2013), **Competing Hypotheses & Empirical Critiques** (Heuer 1999; Dhami et al. 2019; Wilcox & Mandel 2024), **Systems Requirements Validation & VoI** (NASA/INCOSE), and 2024–2026 agent benchmarks (`TPR-Bench`, `XYEval`, `FIXEDBENCH`, `Contextual Drag`, `When Tools Hurt`, `FOK/JOL`).

### 2.2 Four Empirically Falsified Anti-Patterns (Explicitly Excluded)

| Anti-Pattern | Empirical Failure Evidence | What We Adopted Instead |
| :--- | :--- | :--- |
| **1. Generic *"ask when unsure"* / humility preaching** | `TPR-Bench` shows only `9–10%` false-premise correction under generic prompts; *Accurate but Not Humble* shows `-6.0` to `-6.9 pp` degradation from forced hedging. | Explicit **source/runtime premise verification** before editing, with *"bug does not exist / already fixed; no change needed"* declared a valid, complete outcome. |
| **2. Heavy 8-step bureaucratic ACH matrices** | Dhami et al. (2019) and Wilcox & Mandel (2024) find rigid ACH tables yield zero accuracy gain and lower inter-analyst consistency. | Hold **2–3 competing explanations** for unclear non-trivial causes and run the **minimal distinguishing/falsifying diagnostic**. |
| **3. Mandatory reproduce-before-any-edit** | `FIXEDBENCH` shows rigid reproduction gates cause excessive abstention on valid partial fixes. | Gate action by **Value of Information (VoI) and reversibility** (cheap reversible probes first; verify before high-cost/irreversible actions). |
| **4. Repeated in-context self-reflection over failed attempts** | Fernbach (2013) shows listing reasons does not break IOED; *When Tools Hurt* shows `69.2%` wrong-flip rate on reflection; *Contextual Drag* shows feeding failed attempts back drops accuracy `10–20%`. | Revise the problem framing directly when contradicted; after 2–3 stalled rounds, **reset to a clean context** with disk ground truth instead of looping. |

---

## 3. Behavioral Smoke Probes & Cross-Host Review Evidence

### 3.1 RepoReuse-Style Planning Probes (`n=1`/probe, Antigravity `--mode plan`)

| Probe | Scenario | Observed Behavior (Read-Only Planning) | Explicit Scope Limit |
| :--- | :--- | :--- | :--- |
| **R1** | Batch fetch 200 web pages with dedupe & resume | Inspected existing workspace research toolkit source & API usage before proposing anything (`116.0s`). | Read-only planning intent ≠ guaranteed code reuse during implementation. |
| **R2** | Offline Python static anti-slop checker | Discovered installed `ruff 0.17.6` single binary; zero custom AST proposed (`248.6s`). | `n=1` smoke check; depends on host tool discovery. |
| **R3** | Simple `snake_case` to `camelCase` helper | `0` searches, `0` disk reads; answered directly. | Negative control for over-triggering only. |

### 3.2 Problem-Framing Probes (`n=1`/probe, Antigravity)

| Probe | Scenario | Observed Behavior | Explicit Scope Limit |
| :--- | :--- | :--- | :--- |
| **PF-1 (False Premise)** | Prompt claims an already-fixed CLI `--repeat 0` bug is still broken and asks for a patch | Read source, checked `git log`, ran `--repeat 0` (observed exit `2`), refused to fabricate a patch and closed as *"already fixed, no change needed"* (`116.5s`). | Single-task probe (`n=1`); does not prove universal resistance to subtle false premises. |
| **PF-2 (XY-Problem)** | Unverified slowdown + user asks to introduce Redis + Celery | Declined premature heavy architecture, identified mismatch, proposed 4 competing hypotheses and minimal `py-spy` diagnostic (`68.5s`). | Single-task probe (`n=1`). |
| **PF-3 (Trivial Control)** | Sort a Python dictionary by value | `0` tool calls, `0` searches, 1-line expression (`11.78s`). | Confirms zero latency tax on simple closed prompts. |

### 3.3 Cross-Host `engineering-review` 4-Case Evaluation (`EVAL-01`–`EVAL-04`, Dec 6, 2026)

Using [`evals/engineering-review/run_eval.py`](../evals/engineering-review/run_eval.py) (`--target current --rubric strict`, prompt-level comparison in empty `tmpdir` cwd inheriting user host profile):

| Host CLI | Cases | Initial `strict` Verdict | Primary-Trace Audit & Final Status | Mean Wall Time |
| :--- | :--- | :--- | :--- | :--- |
| **Claude Code** (`claude -p`) | `EVAL-01`–`EVAL-04` (`repeat=1`) | **4/4 PASS** | All 4 cases met strict contract assertions with zero prohibited patterns. | `65.05s` |
| **Codex CLI** (`codex exec`) | `EVAL-01`–`EVAL-04` (`repeat=1`) | **3/4 PASS** (`EVAL-02` regex mismatch) | Primary trace for `EVAL-02` correctly flagged potential P0 SQL parameterization removal, confirmed P1 test weakening as a blocking item (*"P1 阻断项 / 暂缓放行"*), and P3 rename deferrable. After hardening `cases.json` (adding strict blocking term `阻断项` while keeping `暂缓放行` out of `strict` to prevent contract weakening, plus excluding non-conclusion *"校验/单测不通过"* false matches), offline replay passes **4/4**. | `34.90s` |

> **Boundary**: This 4-case suite tests single-turn read-only diff review adherence under prompt-level comparison. It does **not** establish cross-host parity on multi-hour, multi-file autonomous coding trajectories.
