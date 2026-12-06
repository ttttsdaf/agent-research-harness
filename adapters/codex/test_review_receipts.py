"""Offline self-contained unit tests for Codex CLI child review receipt verification."""

from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

ADAPTER_DIR = Path(__file__).resolve().parent
if str(ADAPTER_DIR) not in sys.path:
    sys.path.insert(0, str(ADAPTER_DIR))

import review_receipts


def collab_event(tool: str, sender: str, receivers: list[str], states: dict | None = None) -> dict:
    item = {
        "type": "collab_tool_call",
        "tool": tool,
        "status": "completed",
        "sender_thread_id": sender,
        "receiver_thread_ids": receivers,
    }
    if states is not None:
        item["agents_states"] = states
    return {"type": "item.completed", "item": item}


class ReviewReceiptsTests(unittest.TestCase):
    def test_requires_distinct_spawned_children_with_nonempty_messages_and_turn_completed(self) -> None:
        parent = "parent-thread"
        valid_events = [
            {"type": "thread.started", "thread_id": parent},
            collab_event("spawn_agent", parent, ["child-a"]),
            collab_event("spawn_agent", parent, ["child-b"]),
            collab_event(
                "wait",
                parent,
                ["child-a", "child-b"],
                {
                    "child-a": {"status": "completed", "message": "Spec check passed"},
                    "child-b": {"status": "completed", "message": "Quality check passed"},
                },
            ),
            {"type": "turn.completed"},
        ]
        res = review_receipts.audit_events(valid_events, required=2)
        self.assertTrue(res["review_receipts_verified"])
        self.assertEqual(res["logged_spawn_count"], 2)
        self.assertEqual(res["logged_receipt_count"], 2)

        no_turn = valid_events[:-1]
        self.assertFalse(review_receipts.audit_events(no_turn, required=2)["review_receipts_verified"])

    def test_rejects_empty_wait_duplicate_child_or_empty_message(self) -> None:
        parent = "parent-thread"
        empty_wait = [
            {"type": "thread.started", "thread_id": parent},
            collab_event("wait", parent, [], {}),
            {"type": "turn.completed"},
        ]
        self.assertFalse(review_receipts.audit_events(empty_wait, required=2)["review_receipts_verified"])

        duplicate_child = [
            {"type": "thread.started", "thread_id": parent},
            collab_event("spawn_agent", parent, ["child-a"]),
            collab_event("wait", parent, ["child-a"], {"child-a": {"status": "completed", "message": "ok"}}),
            collab_event("wait", parent, ["child-a"], {"child-a": {"status": "completed", "message": "ok2"}}),
            {"type": "turn.completed"},
        ]
        res_dup = review_receipts.audit_events(duplicate_child, required=2)
        self.assertEqual(res_dup["logged_receipt_count"], 1)
        self.assertFalse(res_dup["review_receipts_verified"])

        null_receivers = [
            {"type": "thread.started", "thread_id": ""},
            collab_event("spawn_agent", "", ["child-a"]),
            {
                "type": "item.completed",
                "item": {
                    "type": "collab_tool_call",
                    "tool": "wait",
                    "status": "completed",
                    "sender_thread_id": "",
                    "receiver_thread_ids": None,
                },
            },
            {"type": "turn.completed"},
        ]
        self.assertFalse(review_receipts.audit_events(null_receivers, required=1)["review_receipts_verified"])

    def test_cli_exit_codes_for_fake_and_valid_traces(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_trace = Path(tmpdir) / "empty-wait.jsonl"
            bad_rows = [
                {"type": "thread.started", "thread_id": "p"},
                collab_event("wait", "p", [], {}),
                {"type": "turn.completed"},
            ]
            bad_trace.write_text("\n".join(json.dumps(r) for r in bad_rows), encoding="utf-8")
            buf_bad = io.StringIO()
            with contextlib.redirect_stdout(buf_bad):
                code_bad = review_receipts.main([str(bad_trace), "--required", "2"])
            self.assertEqual(code_bad, 2)
            self.assertFalse(json.loads(buf_bad.getvalue())["review_receipts_verified"])

            ok_trace = Path(tmpdir) / "ok.jsonl"
            ok_rows = [
                {"type": "thread.started", "thread_id": "p"},
                collab_event("spawn_agent", "p", ["c1", "c2"]),
                collab_event(
                    "wait",
                    "p",
                    ["c1", "c2"],
                    {
                        "c1": {"status": "completed", "message": "ok1"},
                        "c2": {"status": "completed", "message": "ok2"},
                    },
                ),
                {"type": "turn.completed"},
            ]
            ok_trace.write_text("\n".join(json.dumps(r) for r in ok_rows), encoding="utf-8")
            buf_ok = io.StringIO()
            with contextlib.redirect_stdout(buf_ok):
                code_ok = review_receipts.main([str(ok_trace), "--required", "2"])
            self.assertEqual(code_ok, 0)
            self.assertTrue(json.loads(buf_ok.getvalue())["review_receipts_verified"])

    def test_does_not_mix_receipts_across_turns_or_accept_incomplete_latest_turn(self) -> None:
        parent = "parent-thread"
        cross_turn_mix = [
            {"type": "thread.started", "thread_id": parent},
            {"type": "turn.started"},
            collab_event("spawn_agent", parent, ["child-a"]),
            collab_event("wait", parent, ["child-a"], {"child-a": {"status": "completed", "message": "t1"}}),
            {"type": "turn.completed"},
            {"type": "turn.started"},
            collab_event("spawn_agent", parent, ["child-b"]),
            collab_event("wait", parent, ["child-b"], {"child-b": {"status": "completed", "message": "t2"}}),
            {"type": "turn.completed"},
        ]
        res_mix = review_receipts.audit_events(cross_turn_mix, required=2)
        self.assertEqual(res_mix["turn_count"], 2)
        self.assertEqual(res_mix["logged_receipt_count"], 1)
        self.assertFalse(res_mix["review_receipts_verified"])

        incomplete_latest = [
            {"type": "thread.started", "thread_id": parent},
            {"type": "turn.started"},
            collab_event("spawn_agent", parent, ["child-a", "child-b"]),
            collab_event(
                "wait",
                parent,
                ["child-a", "child-b"],
                {
                    "child-a": {"status": "completed", "message": "ok1"},
                    "child-b": {"status": "completed", "message": "ok2"},
                },
            ),
            {"type": "turn.completed"},
            {"type": "turn.started"},
            collab_event("spawn_agent", parent, ["child-c"]),
        ]
        res_inc = review_receipts.audit_events(incomplete_latest, required=2)
        self.assertEqual(res_inc["turn_count"], 2)
        self.assertFalse(res_inc["turn_completed"])
        self.assertFalse(res_inc["review_receipts_verified"])

        valid_latest_turn = [
            {"type": "thread.started", "thread_id": parent},
            {"type": "turn.started"},
            collab_event("spawn_agent", parent, ["old-child"]),
            {"type": "turn.completed"},
            {"type": "turn.started"},
            collab_event("spawn_agent", parent, ["c1", "c2"]),
            collab_event(
                "wait",
                parent,
                ["c1", "c2"],
                {
                    "c1": {"status": "completed", "message": "r1"},
                    "c2": {"status": "completed", "message": "r2"},
                },
            ),
            {"type": "turn.completed"},
            {"type": "thread.completed"},
        ]
        res_valid = review_receipts.audit_events(valid_latest_turn, required=2)
        self.assertEqual(res_valid["turn_count"], 2)
        self.assertTrue(res_valid["review_receipts_verified"])


if __name__ == "__main__":
    unittest.main()
