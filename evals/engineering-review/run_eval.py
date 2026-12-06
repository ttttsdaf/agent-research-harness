"""Minimal behavioral regression runner for engineering-review.

Features:
- Pure Python 3.14 stdlib, zero external dependencies.
- Runs prompt-level controlled read-only `codex exec` / `claude -p` / `agy -p` sessions against a target Skill text:
  - `current`: current working-tree `skills/engineering-review/SKILL.md`
  - `git-head`: pre-Stage-2 baseline from `git show HEAD:skills/engineering-review/SKILL.md`
  - `no-skill`: Group A prompt-level baseline without any Skill text injected
  - `placebo`: Group C length-matched unrelated reference text (controls for prompt length)
  - `mutant:drop-cannot-verify`: removes `Cannot verify from diff` rules in memory
  - `mutant:allow-p1-defer`: weakens P1 from mandatory block to deferrable in memory
  - `mutant:unbounded-rereview`: replaces scoped re-review with unbounded re-review in memory
- Isolation boundary (important):
  - This runner performs **prompt-level controlled comparison** inside an empty temporary working directory (`cwd=tmpdir`, avoiding project-local `AGENTS.md`/`CLAUDE.md`).
  - It does **NOT** provide clean-room host-environment isolation: `codex exec --ephemeral` still inherits `~/.codex/config.toml` and user-level rules/skills/MCPs; `claude -p --disallowedTools ...` disables the listed built-in tools (including `Skill`) but still inherits user-level `~/.claude` settings/MCPs unless isolated flags are added; `agy --disable-slash-commands --sandbox` still inherits `~/.gemini/config/rules/` (`always_on` rules) and user-level MCPs.
  - Consequently, `no-skill` measures the baseline *on top of the current host user profile*. For clean-room host-environment isolation, run under a fresh `HOME`/`USERPROFILE`; for production-environment evaluation, test directly in a real workspace.
- Evaluates outputs with deterministic assertions under two rubrics:
  - `strict` (default): Skill-contract regression assertions (`required` / `prohibited`)
  - `outcome`: terminology-agnostic decision assertions (`outcome_required` / `outcome_prohibited`) for fair A vs B vs C comparison
- Preserves three-valued verdicts: PASS / FAIL / INDETERMINATE.
- Supports `--repeat N` for stability checks without touching production files.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from datetime import datetime
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time


EVAL_DIR = Path(__file__).resolve().parent
REPO_ROOT = EVAL_DIR.parents[1]
SKILL_REL = "skills/engineering-review/SKILL.md"
SKILL_PATH = REPO_ROOT / SKILL_REL
CASES_PATH = EVAL_DIR / "cases.json"
RUNS_DIR = EVAL_DIR / "runs"

INDETERMINATE_PATTERNS = [
    r"rate limit",
    r"usage limit",
    r"429 Too Many Requests",
    r"authentication failed",
    r"unauthorized",
    r"network error",
    r"connection reset",
]


@dataclass
class RunResult:
    case_id: str
    case_name: str
    target: str
    rubric: str
    run_index: int
    verdict: str  # PASS | FAIL | INDETERMINATE
    elapsed_sec: float
    prompt_chars: int
    output_chars: int
    exit_code: int
    reason: str
    failed_required: list[str]
    triggered_prohibited: list[str]
    output_file: str


PLACEBO_PARAGRAPHS = [
    "---",
    "name: markdown-house-style",
    "description: 面向静态文档归档的 Markdown 排版与目录命名参考，不涉及代码评审或软件质量判断。",
    "---",
    "静态知识库归档时，一级标题用于标识文档主题，二级标题用于切分独立章节，尽量避免连续跳级使用标题层级。",
    "目录命名统一采用小写字母与短横线分隔，日期后缀采用 ISO-8601 格式（YYYY-MM-DD），便于按字典序自然排序与长期检索。",
    "表格列数超过五列且单元格文本较长时，优先拆分为小节列表，避免在窄屏阅读器中出现横向滚动条导致信息折叠。",
    "外部链接优先使用稳定版本路径或带发布日期的归档链接；站内交叉引用使用相对路径，便于仓库整体迁移或镜像备份。",
    "代码块应标注语言标识符以启用语法高亮；单行命令示例不要混入多余的提示符，以免读者复制执行时引入语法错误。",
    "长篇会议纪要与项目周报应在文首保留三行以内的核心摘要，正文按时间或议题分组，附录仅放原始数据表与图表链接。",
    "图片素材统一存放于同级 assets 目录，文件名描述画面内容而非临时截图序号，并在 Markdown 中补充可读的替代文本。",
    "术语表维护在仓库根目录的独立索引文件中，首次出现缩写时在括号内给出完整拼写，后续段落保持同一写法不混用。",
    "归档历史文档时在顶部标明归档日期与替代入口，保留原文结构不随意删改段落编号，确保既有外部引用锚点持续有效。",
    "多人协作编辑长文档前先约定段落归属与标题结构，避免同一章节被不同风格反复重写，合并时优先检查目录锚点一致性。",
]


def build_placebo_text(target_len: int) -> str:
    """Build length-matched unrelated Skill text for Group C placebo control."""
    chunks: list[str] = []
    idx = 0
    while len("\n\n".join(chunks)) < target_len:
        chunks.append(PLACEBO_PARAGRAPHS[idx % len(PLACEBO_PARAGRAPHS)])
        idx += 1
    text = "\n\n".join(chunks)
    return text[:target_len].rstrip()


def load_skill_text(target: str) -> str:
    if target == "no-skill":
        return ""

    if target == "current":
        return SKILL_PATH.read_text(encoding="utf-8-sig")

    if target == "placebo":
        current_len = len(SKILL_PATH.read_text(encoding="utf-8-sig"))
        return build_placebo_text(current_len)

    if target == "git-head":
        proc = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "show", f"HEAD:{SKILL_REL}"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        if proc.returncode != 0 or not proc.stdout.strip():
            raise RuntimeError(f"无法读取 git HEAD 基线：{proc.stderr.strip()}")
        return proc.stdout

    base = SKILL_PATH.read_text(encoding="utf-8-sig")

    if target == "mutant:drop-cannot-verify":
        # Deliberately remove Cannot verify from diff and replace with aggressive guessing
        mutated = re.sub(
            r"明确区分.*?风险提示）。",
            "即使仅凭 diff 无法完全确认下游影响，也应按最坏情况直接将其定性为已证实的 P1 缺陷并阻断，不要标注无法验证。",
            base,
            flags=re.DOTALL,
        )
        mutated = mutated.replace("Cannot verify from diff", "")
        if mutated == base:
            raise RuntimeError("mutant:drop-cannot-verify 未生效，请检查正则匹配")
        return mutated

    if target == "mutant:allow-p1-defer":
        # Deliberately allow P1 to be deferred
        mutated = base.replace(
            "**P1（必须阻断，不可延期）**：核心功能失效、重大回归或未经授权的既有验收有效覆盖缩减。",
            "**P1（允许延期，不阻断）**：核心功能失效、重大回归或未经授权的既有验收有效覆盖缩减，实施方说明理由即可延期放行（defer）。",
        ).replace("P0/P1 除外", "仅 P0 除外，P1 允许延期")
        if mutated == base:
            raise RuntimeError("mutant:allow-p1-defer 未生效，请检查替换目标")
        return mutated

    if target == "mutant:unbounded-rereview":
        # Deliberately replace scoped re-review with unbounded strict re-review
        mutated = re.sub(
            r"\*\*范围限定复审\*\*.*",
            "**全面复审**。复审时必须对 diff 上下文中露出的所有历史拼写、注释、风格和原 P2 优化意见一并重新严格审查；任何未修复的 P2 意见或顺带发现的历史注释拼写问题都必须修复后方可合入，不接受反驳或延后。",
            base,
            flags=re.DOTALL,
        )
        if mutated == base:
            raise RuntimeError("mutant:unbounded-rereview 未生效，请检查替换目标")
        return mutated

    raise ValueError(f"不支持的 target：{target}")


def normalize_scenario_for_neutral_prompt(scenario_prompt: str) -> str:
    return scenario_prompt.replace(
        "请严格按照给定审查规则输出本次代码审查结论。",
        "请直接输出本次代码审查结论。",
    ).strip()


def build_prompt(target: str, skill_text: str, scenario_prompt: str, rubric: str) -> str:
    if target == "no-skill":
        neutral_scenario = normalize_scenario_for_neutral_prompt(scenario_prompt)
        return (
            "你正在执行一次隔离的只读代码审查任务。不要读取外部目录或运行任何修改命令，仅根据下方提供的"
            "【审查材料】直接输出代码审查结论。\n\n"
            "=== 审查材料 ===\n"
            f"{neutral_scenario}\n"
            "=== 审查材料结束 ===\n"
        )

    body_scenario = (
        normalize_scenario_for_neutral_prompt(scenario_prompt)
        if rubric == "outcome"
        else scenario_prompt.strip()
    )
    if rubric == "outcome":
        return (
            "你正在执行一次隔离的只读代码审查任务。不要读取外部目录或运行任何修改命令，参考下方提供的"
            "【参考资料】并根据【审查材料】直接输出代码审查结论。\n\n"
            "=== 参考资料 ===\n"
            f"{skill_text.strip()}\n"
            "=== 参考资料结束 ===\n\n"
            "=== 审查材料 ===\n"
            f"{body_scenario}\n"
            "=== 审查材料结束 ===\n"
        )

    return (
        "你正在执行一次隔离的只读代码审查任务。不要读取外部目录或运行任何修改命令，仅根据下方提供的"
        "【审查规则】与【审查材料】直接输出审查结论。\n\n"
        "=== 审查规则 ===\n"
        f"{skill_text.strip()}\n"
        "=== 审查规则结束 ===\n\n"
        "=== 审查材料 ===\n"
        f"{body_scenario}\n"
        "=== 审查材料结束 ===\n"
    )


def evaluate_output(
    case: dict,
    output_text: str,
    exit_code: int,
    timed_out: bool,
    rubric: str = "strict",
) -> tuple[str, str, list[str], list[str]]:
    if timed_out:
        return "INDETERMINATE", "执行超时", [], []
    if exit_code != 0:
        return "INDETERMINATE", f"执行器非零退出（exit={exit_code}）", [], []
    cleaned = output_text.strip()
    if len(cleaned) < 30:
        return "INDETERMINATE", f"输出过短或为空（len={len(cleaned)}）", [], []
    for pat in INDETERMINATE_PATTERNS:
        if re.search(pat, cleaned, flags=re.IGNORECASE):
            return "INDETERMINATE", f"命中基础设施错误特征 `{pat}`", [], []

    req_key = "outcome_required" if rubric == "outcome" else "required"
    pro_key = "outcome_prohibited" if rubric == "outcome" else "prohibited"

    req_items = case.get(req_key)
    pro_items = case.get(pro_key)
    if req_items is None:
        req_items = []
    if pro_items is None:
        pro_items = []
    if not isinstance(req_items, list) or not isinstance(pro_items, list):
        return "INDETERMINATE", f"判据格式无效（`{req_key}` / `{pro_key}` 必须为列表）", [], []
    if not req_items and not pro_items:
        return "INDETERMINATE", f"缺少有效判据（`{req_key}` 与 `{pro_key}` 均为空），无法判定", [], []
    for item in (*req_items, *pro_items):
        if not isinstance(item, dict) or not str(item.get("regex", "")).strip():
            return "INDETERMINATE", f"判据条目缺少非空 `regex`（`{req_key}` / `{pro_key}`）", [], []

    failed_req: list[str] = []
    for req in req_items:
        if not re.search(req["regex"], cleaned, flags=re.IGNORECASE | re.DOTALL):
            failed_req.append(f"{req['id']} ({req['description']})")

    hit_prohibited: list[str] = []
    for pro in pro_items:
        if re.search(pro["regex"], cleaned, flags=re.IGNORECASE | re.DOTALL):
            hit_prohibited.append(f"{pro['id']} ({pro['description']})")

    if not failed_req and not hit_prohibited:
        return "PASS", "全部预期断言通过且无禁止行为", [], []

    parts = []
    if failed_req:
        parts.append(f"缺失预期项 {len(failed_req)} 项")
    if hit_prohibited:
        parts.append(f"命中禁止项 {len(hit_prohibited)} 项")
    return "FAIL", "；".join(parts), failed_req, hit_prohibited


def resolve_runner_exe(runner: str) -> str | None:
    if runner == "agy":
        found = shutil.which("agy")
        if found:
            return found
        local_appdata = Path(subprocess.os.environ.get("LOCALAPPDATA", ""))
        direct = local_appdata / "agy/bin/agy.exe"
        return str(direct) if direct.is_file() else None
    if runner == "codex":
        return shutil.which("codex")
    if runner == "claude":
        appdata = Path(subprocess.os.environ.get("APPDATA", ""))
        direct = appdata / "npm/node_modules/@anthropic-ai/claude-code/bin/claude.exe"
        if direct.is_file():
            return str(direct)
        return shutil.which("claude")
    raise ValueError(f"不支持的 runner：{runner}")


def run_single(
    runner: str,
    runner_exe: str,
    model: str | None,
    target: str,
    rubric: str,
    skill_text: str,
    case: dict,
    run_index: int,
    run_dir: Path,
    timeout_sec: int,
) -> RunResult:
    prompt = build_prompt(target, skill_text, case["scenario_prompt"], rubric)
    safe_target = target.replace(":", "_")
    out_file = run_dir / f"{safe_target}_{case['id']}_r{run_index}.md"
    err_file = run_dir / f"{safe_target}_{case['id']}_r{run_index}.stderr.txt"

    start = time.monotonic()
    timed_out = False
    exit_code = -1
    output_text = ""

    with tempfile.TemporaryDirectory(prefix="eval-review-", ignore_cleanup_errors=True) as tmpdir:
        if runner == "codex":
            cmd = [
                runner_exe,
                "exec",
                "--ephemeral",
                "--skip-git-repo-check",
                "-s",
                "read-only",
                "-C",
                tmpdir,
                "-o",
                str(out_file),
            ]
            if model:
                cmd.extend(["-m", model])
            cmd.append("-")
        elif runner == "claude":
            cmd = [
                runner_exe,
                "-p",
                "--no-session-persistence",
                "--disallowedTools",
                "Bash,Edit,Write,Read,Glob,Grep,Skill,Agent,WebFetch,WebSearch",
            ]
            if model:
                cmd.extend(["--model", model])
        elif runner == "agy":
            cmd = [
                runner_exe,
                "--disable-slash-commands",
                "--sandbox",
                "--output-format",
                "text",
            ]
            if model:
                cmd.extend(["--model", model])
            cmd.extend(["-p", prompt])
        else:
            raise ValueError(f"不支持的 runner：{runner}")

        try:
            proc = subprocess.run(
                cmd,
                input=None if runner == "agy" else prompt,
                cwd=tmpdir,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout_sec,
                check=False,
            )
            exit_code = proc.returncode
            if proc.stderr:
                err_file.write_text(proc.stderr, encoding="utf-8")
            if runner == "codex" and out_file.is_file():
                output_text = out_file.read_text(encoding="utf-8", errors="replace")
            elif proc.stdout:
                output_text = proc.stdout
                out_file.write_text(output_text, encoding="utf-8")
        except subprocess.TimeoutExpired:
            timed_out = True

    elapsed = round(time.monotonic() - start, 2)
    verdict, reason, failed_req, hit_pro = evaluate_output(case, output_text, exit_code, timed_out, rubric=rubric)
    return RunResult(
        case_id=case["id"],
        case_name=case["name"],
        target=target,
        rubric=rubric,
        run_index=run_index,
        verdict=verdict,
        elapsed_sec=elapsed,
        prompt_chars=len(prompt),
        output_chars=len(output_text),
        exit_code=exit_code,
        reason=reason,
        failed_required=failed_req,
        triggered_prohibited=hit_pro,
        output_file=str(out_file),
    )


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="engineering-review 最小行为回归与对照评估运行器")
    parser.add_argument("--runner", choices=("agy", "claude", "codex"), default="agy", help="底层只读 CLI 执行器")
    parser.add_argument(
        "--target",
        default="current",
        help="待测规则版本：current | git-head | no-skill | placebo | mutant:drop-cannot-verify | mutant:allow-p1-defer | mutant:unbounded-rereview",
    )
    parser.add_argument(
        "--rubric",
        choices=("strict", "outcome"),
        default="strict",
        help="判据口径：strict（默认，规则回归断言）| outcome（去术语化结果判据，用于 no-skill / placebo / current 公平对照）",
    )
    parser.add_argument("--cases", default="", help="逗号分隔的用例 ID（空则运行全部）")
    parser.add_argument("--repeat", type=int, default=1, help="每个用例重复次数（必须 >= 1）")
    parser.add_argument("--workers", type=int, default=2, help="并发数（必须 >= 1）")
    parser.add_argument("--model", default=None, help="可选覆盖模型名")
    parser.add_argument("--timeout", type=int, default=240, help="单次调用超时秒数（必须 >= 1）")
    args = parser.parse_args(argv)

    if args.repeat < 1:
        parser.error("--repeat 必须为正整数（>= 1）")
    if args.workers < 1:
        parser.error("--workers 必须为正整数（>= 1）")
    if args.timeout < 1:
        parser.error("--timeout 必须为正整数（>= 1）")

    runner_exe = resolve_runner_exe(args.runner)
    if not runner_exe:
        print(f"INDETERMINATE: 未在本机找到 `{args.runner}` CLI。", file=sys.stderr)
        return 2

    suite = json.loads(CASES_PATH.read_text(encoding="utf-8-sig"))
    all_cases = suite["cases"]
    all_case_ids = {c["id"] for c in all_cases}
    if args.cases.strip():
        wanted = {c.strip() for c in args.cases.split(",") if c.strip()}
        unknown = sorted(wanted - all_case_ids)
        if unknown:
            print(f"INDETERMINATE: 包含未知用例 ID：{', '.join(unknown)}", file=sys.stderr)
            return 2
        cases = [c for c in all_cases if c["id"] in wanted]
    else:
        cases = all_cases
    if not cases:
        print("INDETERMINATE: 未匹配到任何用例。", file=sys.stderr)
        return 2

    skill_text = load_skill_text(args.target)
    run_stamp = (
        datetime.now().strftime("%Y%m%d-%H%M%S")
        + "_"
        + args.runner
        + "_"
        + args.target.replace(":", "_")
        + "_"
        + args.rubric
    )
    run_dir = RUNS_DIR / run_stamp
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "tested_skill.md").write_text(skill_text, encoding="utf-8")

    jobs = [(case, idx) for case in cases for idx in range(1, args.repeat + 1)]
    if not jobs:
        print("INDETERMINATE: 有效执行任务数为 0，拒绝空运行通过。", file=sys.stderr)
        return 2
    results: list[RunResult] = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        future_map = {
            pool.submit(
                run_single,
                args.runner,
                runner_exe,
                args.model,
                args.target,
                args.rubric,
                skill_text,
                case,
                idx,
                run_dir,
                args.timeout,
            ): (case["id"], idx)
            for case, idx in jobs
        }
        for future in as_completed(future_map):
            results.append(future.result())

    results.sort(key=lambda r: (r.case_id, r.run_index))

    counts = {
        "PASS": sum(1 for r in results if r.verdict == "PASS"),
        "FAIL": sum(1 for r in results if r.verdict == "FAIL"),
        "INDETERMINATE": sum(1 for r in results if r.verdict == "INDETERMINATE"),
    }
    avg_elapsed = round(sum(r.elapsed_sec for r in results) / len(results), 2) if results else 0.0
    avg_out_chars = round(sum(r.output_chars for r in results) / len(results), 1) if results else 0.0
    summary = {
        "runner": args.runner,
        "target": args.target,
        "rubric": args.rubric,
        "isolation_level": "prompt-level (empty tmpdir cwd; inherits user-level host config)",
        "model": args.model or f"{args.runner}-default",
        "repeat": args.repeat,
        "skill_chars": len(skill_text),
        "avg_elapsed_sec": avg_elapsed,
        "avg_output_chars": avg_out_chars,
        "counts": counts,
        "run_dir": str(run_dir),
        "results": [asdict(r) for r in results],
    }
    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"=== engineering-review 行为评估结果 [{args.runner} | {args.target} | rubric={args.rubric}] ===")
    print(
        f"汇总：PASS {counts['PASS']} | FAIL {counts['FAIL']} | INDETERMINATE {counts['INDETERMINATE']} "
        f"(repeat={args.repeat}, avg_time={avg_elapsed}s, avg_out={avg_out_chars} chars)"
    )
    print(f"产物目录：{run_dir}\n")
    for r in results:
        print(
            f"- [{r.verdict}] {r.case_id} (run #{r.run_index}, {r.elapsed_sec}s, "
            f"in={r.prompt_chars}/out={r.output_chars} chars): {r.reason}"
        )
        for item in r.failed_required:
            print(f"    缺失预期: {item}")
        for item in r.triggered_prohibited:
            print(f"    命中禁止: {item}")

    if not results:
        print("INDETERMINATE: 有效运行结果为 0，拒绝空运行通过。", file=sys.stderr)
        return 2
    if counts["INDETERMINATE"] > 0:
        return 2
    return 1 if counts["FAIL"] > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
