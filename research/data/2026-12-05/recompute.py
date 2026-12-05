"""Recompute headline statistics and check coverage of the published records."""

import json
from decimal import Decimal
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parent


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def by_id(rows, expected, label):
    index = {row["id"]: row for row in rows}
    require(len(index) == len(rows) and index.keys() == expected, f"{label}: missing or duplicate ID")
    return index


def score(row, axes, label):
    values = [row[axis] for axis in axes]
    require(all(type(v) is int and 0 <= v <= 2 for v in values), f"{label}: invalid score")
    total = sum(values)
    require(total == row["total"], f"{label}: inconsistent total")
    return total


def telemetry(rows):
    keys = ("wall_s", "input_tokens", "output_tokens")
    return tuple(mean(Decimal(str(row[key])) for row in rows) for key in keys)


def change(new, old):
    return 100 * (new / old - 1)


def domain():
    arms = ("A", "R", "S")
    tasks = tuple(f"D{n}" for n in range(1, 9))
    open_tasks = ("D1", "D2", "D3", "D4", "D7", "D8")
    rows = load("domain-runs.json")
    index = by_id(rows, {f"{task}-{arm}" for task in tasks for arm in arms}, "domain")
    marks = load("domain-scores.json")
    print("Domain | arm | six-task score | wall s | searches | all-task wall s")
    for arm in arms:
        key = arm.lower()
        cohort = [index[f"{task}-{arm}"] for task in open_tasks]
        total = sum(
            score(marks["uncontaminated_open_tasks"][task][key],
                  [f"{task}.{axis}" for axis in range(1, 6)], f"{task}-{arm}")
            for task in open_tasks
        )
        require(total == marks["uncontaminated_totals_60"][key], f"{arm}: domain total")
        d5 = index[f"D5-{arm}"]
        require(d5["research_calls"] == marks["d5_negative_control"][key]["research_calls"] == 0,
                f"{arm}: D5 negative control")
        d6 = marks["contaminated_all_arms_searched_D6"][key]
        score(d6, [f"D6.{axis}" for axis in range(1, 6)], f"D6-{arm}")
        require(d6["res"] == index[f"D6-{arm}"]["research_calls"] > 0, f"{arm}: D6 trigger")
        all_wall = mean(index[f"{task}-{arm}"]["wall_s"] for task in tasks)
        searches = sum(row["research_calls"] for row in cohort)
        print(f"  {arm} | {total}/60 | {telemetry(cohort)[0]:.1f} | {searches} | {all_wall:.1f}")
    return len(rows)


def framing():
    tasks = ("F1", "F2", "F3", "F4")
    arms = ("A", "B", "C")
    repeats = {f"F1-{arm}_R{number}" for arm in ("B", "C") for number in (2, 3)}
    injections = {f"{task}-C_CONTAM" for task in tasks}
    rows = load("framing-runs.json")
    index = by_id(rows, {f"{t}-{a}" for t in tasks for a in arms} | repeats | injections, "framing")
    marks = load("framing-scores.json")
    means = {}
    print("Framing core | arm | S1 / 24 | S2 / 32 | wall s | input | output")
    for arm in arms:
        s1 = s2 = 0
        for task in tasks:
            label = f"{task}-{arm}"
            cell = marks["part1_core_12"][task][arm.lower()]
            a = score(cell["S1"], ("S1.1", "S1.2", "S1.3"), label)
            b = score(cell["S2"], ("S2.1", "S2.2", "S2.3", "S2.4"), label)
            require(a + b == cell["total_14"] and index[label]["batch"] == "core", label)
            s1 += a
            s2 += b
        expected = marks["part1_totals"][arm.lower()]
        require((s1, s2, s1 + s2) == (
            expected["stage1_max24"], expected["stage2_max32"], expected["total_max56"]
        ), f"{arm}: inconsistent framing total")
        means[arm] = telemetry([index[f"{task}-{arm}"] for task in tasks])
        wall, inputs, outputs = means[arm]
        print(f"  {arm} | {s1} | {s2} | {wall:.2f} | {inputs:.2f} | {outputs:.2f}")
    for label in sorted(repeats | injections):
        run = index[label]
        mark = marks["part2_ablation_and_replication"][label.replace("-", "_")]
        require(run["batch"] == "follow-up" and run["wall_s"] == mark["wall_s"], label)
        require(0 <= mark["S1"] <= 6 and 0 <= mark["S2"] <= 8
                and mark["S1"] + mark["S2"] == mark["total"], label)
        require(("exclude-from-isolated-timing-inference" in run["flags"]) == (label in repeats), label)
    contaminated = telemetry([index[label] for label in sorted(injections)])
    print(f"  C vs A | wall {change(means['C'][0], means['A'][0]):+.1f}%"
          f" | output {change(means['C'][2], means['A'][2]):+.1f}%")
    print(f"  C vs B | wall {change(means['C'][0], means['B'][0]):+.1f}%"
          f" | input {change(means['C'][1], means['B'][1]):+.1f}%")
    print(f"  C-Contam vs C | wall {contaminated[0]:.2f} s "
          f"({change(contaminated[0], means['C'][0]):+.1f}%)"
          f" | input {contaminated[1]:.0f} ({change(contaminated[1], means['C'][1]):+.1f}%)")
    print(f"  Environment-compromised repeats kept in data but excluded from isolated timing: {len(repeats)}")
    return len(rows)


def conversion():
    rows = load("conversion-runs.json")
    cases = ("F1-B", "F2-B", "F2-C")
    by_id(rows, {f"{case}-review-{arm}" for case in cases for arm in ("A", "B")}, "conversion")
    means = {arm: telemetry([row for row in rows if row["arm"] == arm]) for arm in ("a", "b")}
    print("Conversion | measure | A | B | change")
    for label, before, after in zip(("wall s", "input", "output"), means["a"], means["b"]):
        print(f"  {label} | {before:.2f} | {after:.2f} | {change(after, before):+.1f}%")
    return len(rows)


def main():
    counts = (domain(), framing(), conversion())
    print(f"Recorded runs: {sum(counts)} ({counts[0]} domain, {counts[1]} framing, {counts[2]} review)")


if __name__ == "__main__":
    main()
