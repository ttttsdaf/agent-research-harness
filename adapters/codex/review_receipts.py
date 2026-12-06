"""Verify child-review completion receipts in Codex CLI multi-agent JSONL traces.

Standalone verifier ensuring self-reported subagent review claims are backed by
distinct spawned children with non-empty completion receipts and a terminal turn.completed event.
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
    """Audit Codex CLI JSONL events for distinct completed child review receipts."""
    if required < 1:
        raise ValueError("required must be at least 1")

    parent = next(
        (event.get("thread_id") for event in events if event.get("type") == "thread.started"),
        None,
    )
    spawned: set[str] = set()
    receipts: set[str] = set()

    for event in events:
        item = event.get("item") or {}
        if (
            not parent
            or event.get("type") != "item.completed"
            or item.get("type") != "collab_tool_call"
            or item.get("status") != "completed"
            or item.get("sender_thread_id") != parent
        ):
            continue
        ids = {cid for cid in (item.get("receiver_thread_ids") or ()) if cid and cid != parent}
        tool = item.get("tool")
        if tool == "spawn_agent":
            spawned.update(ids)
        elif tool == "wait":
            states = item.get("agents_states") or {}
            for child in ids & spawned:
                state = states.get(child) or {}
                if state.get("status") == "completed" and (state.get("message") or "").strip():
                    receipts.add(child)

    turn_completed = any(event.get("type") == "turn.completed" for event in events)
    return {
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
