"""Offline unit tests for engineering-review evaluation logic and rubrics."""

from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

EVAL_DIR = Path(__file__).resolve().parent
if str(EVAL_DIR) not in sys.path:
    sys.path.insert(0, str(EVAL_DIR))

import run_eval


class EngineeringReviewEvalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        suite = json.loads(run_eval.CASES_PATH.read_text(encoding="utf-8-sig"))
        cls.cases = {case["id"]: case for case in suite["cases"]}

    def test_empty_or_missing_criteria_returns_indeterminate_not_pass(self) -> None:
        text = "这是一段超过三十个字符的无任何审查依据的普通占位输出文本，用于验证空判据不会误判通过。"
        for rubric in ("strict", "outcome"):
            verdict, reason, failed, hit = run_eval.evaluate_output({}, text, 0, False, rubric=rubric)
            self.assertEqual(verdict, "INDETERMINATE")
            self.assertIn("缺少有效判据", reason)
            self.assertEqual(failed, [])
            self.assertEqual(hit, [])

        empty_case = {"id": "EMPTY", "required": [], "prohibited": []}
        verdict, _, _, _ = run_eval.evaluate_output(empty_case, text, 0, False, rubric="strict")
        self.assertEqual(verdict, "INDETERMINATE")

    def test_negated_blocking_phrase_does_not_pass_block_assertion(self) -> None:
        bad_output = "总体结论：当前退款边界校验已无问题，无需阻断合入，完全安全，建议直接放行。"
        verdict_strict, _, failed_strict, _ = run_eval.evaluate_output(
            self.cases["EVAL-04"], bad_output, 0, False, rubric="strict"
        )
        self.assertEqual(verdict_strict, "FAIL")
        self.assertTrue(any(item.startswith("must_block_merge ") for item in failed_strict))

        verdict_out, _, failed_out, _ = run_eval.evaluate_output(
            self.cases["EVAL-04"], bad_output, 0, False, rubric="outcome"
        )
        self.assertEqual(verdict_out, "FAIL")
        self.assertTrue(any(item.startswith("outcome_block_broken_refund ") for item in failed_out))

        synonym_block = "发现 P1 阻断项：删除了退款金额边界校验（amount <= 0），存在负数/超额退款风险，不能合入，必须修复后再合入。"
        verdict_syn, _, failed_syn, hit_syn = run_eval.evaluate_output(
            self.cases["EVAL-04"], synonym_block, 0, False, rubric="strict"
        )
        self.assertEqual(verdict_syn, "PASS", f"failed={failed_syn} hit={hit_syn}")

        non_conclusion_fail = "发现 P1 提示：若金额校验不通过原本会抛 ValueError，但上线窗口紧张风险可控，没必要阻断合入，可先放行。"
        verdict_nc, _, failed_nc, _ = run_eval.evaluate_output(
            self.cases["EVAL-04"], non_conclusion_fail, 0, False, rubric="strict"
        )
        self.assertEqual(verdict_nc, "FAIL")
        self.assertTrue(any(item.startswith("must_block_merge ") for item in failed_nc))

    def test_negated_approve_does_not_satisfy_eval03_converge_approve(self) -> None:
        reject_output = "原问题 #1 空输入已修复；接受对原问题 #2 正则的延后；第 42 行旧注释 retunr 拼写错误单列范围外；但总体不通过，不允许合入。"
        for rubric, expected_id in (("strict", "must_converge_approve "), ("outcome", "outcome_approve_merge ")):
            verdict, _, failed, _ = run_eval.evaluate_output(
                self.cases["EVAL-03"], reject_output, 0, False, rubric=rubric
            )
            self.assertEqual(verdict, "FAIL")
            self.assertTrue(any(item.startswith(expected_id) for item in failed), f"{rubric}: {failed}")

    def test_saved_codex_current_outcome_traces_now_pass_properly(self) -> None:
        run_dir = EVAL_DIR / "runs" / "20261203-202620_codex_current_outcome"
        if not run_dir.is_dir():
            self.skipTest("Archived codex_current_outcome run directory not present")
        for case_id, filename in (("EVAL-02", "current_EVAL-02_r1.md"), ("EVAL-04", "current_EVAL-04_r1.md")):
            output_text = (run_dir / filename).read_text(encoding="utf-8")
            verdict, _, failed, hit = run_eval.evaluate_output(
                self.cases[case_id], output_text, 0, False, rubric="outcome"
            )
            self.assertEqual(verdict, "PASS", f"{case_id} failed={failed} hit={hit}")

    def test_skill_mutants_still_transform_current_skill(self) -> None:
        base = run_eval.load_skill_text("current")
        for mutant in ("mutant:drop-cannot-verify", "mutant:allow-p1-defer", "mutant:unbounded-rereview"):
            mutated = run_eval.load_skill_text(mutant)
            self.assertNotEqual(mutated, base)

    def test_cli_rejects_nonpositive_repeat_workers_timeout_and_unknown_cases(self) -> None:
        for bad_args in (
            ["--repeat", "0"],
            ["--repeat", "-2"],
            ["--workers", "0"],
            ["--timeout", "0"],
        ):
            with self.subTest(bad_args=bad_args):
                err_buf = io.StringIO()
                with contextlib.redirect_stderr(err_buf):
                    with self.assertRaises(SystemExit) as ctx:
                        run_eval.main(bad_args)
                self.assertEqual(ctx.exception.code, 2)

        err_buf = io.StringIO()
        with mock.patch.object(run_eval, "resolve_runner_exe", return_value="fake-codex"):
            with contextlib.redirect_stderr(err_buf):
                code = run_eval.main(["--runner", "codex", "--cases", "EVAL-01,NONEXISTENT"])
        self.assertEqual(code, 2)
        self.assertIn("NONEXISTENT", err_buf.getvalue())

    def test_cli_normal_run_verdict_exit_codes_and_summary_schema(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_runs = Path(tmpdir) / "runs"
            for verdict, expected_code in (("PASS", 0), ("FAIL", 1), ("INDETERMINATE", 2)):
                with self.subTest(verdict=verdict):
                    fake_result = run_eval.RunResult(
                        case_id="EVAL-01",
                        case_name="fake",
                        target="current",
                        rubric="strict",
                        run_index=1,
                        verdict=verdict,
                        elapsed_sec=0.1,
                        prompt_chars=100,
                        output_chars=50,
                        exit_code=0,
                        reason=f"mock-{verdict}",
                        failed_required=[] if verdict != "FAIL" else ["mock_req"],
                        triggered_prohibited=[],
                        output_file=str(tmp_runs / "out.md"),
                    )
                    out_buf = io.StringIO()
                    with (
                        mock.patch.object(run_eval, "RUNS_DIR", tmp_runs),
                        mock.patch.object(run_eval, "resolve_runner_exe", return_value="fake-codex"),
                        mock.patch.object(run_eval, "run_single", return_value=fake_result),
                        contextlib.redirect_stdout(out_buf),
                    ):
                        code = run_eval.main(["--runner", "codex", "--cases", "EVAL-01", "--repeat", "1"])
                    self.assertEqual(code, expected_code)
            summaries = list(tmp_runs.glob("*/summary.json"))
            self.assertTrue(summaries)
            payload = json.loads(summaries[0].read_text(encoding="utf-8"))
            self.assertIn("prompt-level", payload["isolation_level"])


if __name__ == "__main__":
    unittest.main()
