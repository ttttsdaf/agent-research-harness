"""Verify child-review completion receipts in Codex CLI multi-agent JSONL traces.

Scope and verification contract:
- Intended for single-turn `codex exec --json` traces. When a JSONL trace contains
  multiple turns (e.g., resumed sessions), only the latest turn is audited so earlier
  turns cannot mix receipts into a later turn or mask an incomplete final turn.
- Verifies **structural completion-receipt existence** only: that at least `--required`
  distinct children spawned by the parent thread in the audited turn returned
  `status == "completed"` with a non-empty `message` in `wait` events before
  `turn.completed`.
- Does NOT verify whether a spawned child was a read-only reviewer, whether it inspected
  the actual diff, or whether its findings were substantively valid or adopted.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def load_jsonl_events(trace_path: Path) -> list[dict[str, Any]]:
    """Load non-empty JSON object lines from a JSONL trace file."""
    events: list[dict[str, Any]] = []
    for raw in trace_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line:
            continue
        parsed = json.loads(line)
        if isinstance(parsed, dict):
            events.append(parsed)
    return events


def audit_events(events: list[dict[str, Any]], required: int = 2) -> dict[str, Any]:
    """Audit the latest turn in a Codex CLI JSONL trace for distinct child receipts."""
    if required < 1:
        raise ValueError("required must be at least 1")

    parent = next(
        (event.get("thread_id") for event in events if event.get("type") == "thread.started"),
        None,
    )

    turns: list[dict[str, Any]] = []
    current_turn: dict[str, Any] | None = None

    def start_turn() -> dict[str, Any]:
        turn = {"spawned": set(), "receipts": set(), "completed": False}
        turns.append(turn)
        return turn

    for event in events:
        etype = event.get("type")
        if etype == "thread.started":
            continue
        if etype == "turn.started":
            current_turn = start_turn()
            continue

        is_turn_event = isinstance(etype, str) and etype.startswith(("item.", "turn."))
        if not is_turn_event:
            continue

        if current_turn is None or current_turn["completed"]:
            current_turn = start_turn()

        if etype == "turn.completed":
            current_turn["completed"] = True
            continue
        if etype == "turn.failed":
            current_turn["completed"] = False
            continue

        item = event.get("item") or {}
        if (
            not parent
            or etype != "item.completed"
            or item.get("type") != "collab_tool_call"
            or item.get("status") != "completed"
            or item.get("sender_thread_id") != parent
        ):
            continue
        ids = {cid for cid in (item.get("receiver_thread_ids") or ()) if cid and cid != parent}
        tool = item.get("tool")
        if tool == "spawn_agent":
            current_turn["spawned"].update(ids)
        elif tool == "wait":
            states = item.get("agents_states") or {}
            for child in ids & current_turn["spawned"]:
                state = states.get(child) or {}
                if state.get("status") == "completed" and (state.get("message") or "").strip():
                    current_turn["receipts"].add(child)

    latest = turns[-1] if turns else {"spawned": set(), "receipts": set(), "completed": False}
    turn_completed = bool(latest["completed"])
    spawned = latest["spawned"]
    receipts = latest["receipts"]
    return {
        "audit_scope": "latest_turn",
        "turn_count": len(turns),
        "turn_completed": turn_completed,
        "required_distinct_children": required,
        "logged_spawn_count": len(spawned),
        "logged_receipt_count": len(receipts),
        "review_receipts_verified": turn_completed and len(receipts) >= required,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, help="Path to JSONL event trace")
    parser.add_argument("--required", type=int, default=2, help="Minimum distinct child receipts")
    args = parser.parse_args(argv)
    if args.required < 1:
        parser.error("--required must be positive")
    events = load_jsonl_events(args.trace)
    result = audit_events(events, args.required)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["review_receipts_verified"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
