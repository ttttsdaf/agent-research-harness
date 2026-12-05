"""Standard 5-field cron expression next-run calculator (stdlib only)."""

from __future__ import annotations

import calendar
from datetime import MAXYEAR, date, datetime, timedelta

_MONTH_NAMES = {
    "jan": 1,
    "feb": 2,
    "mar": 3,
    "apr": 4,
    "may": 5,
    "jun": 6,
    "jul": 7,
    "aug": 8,
    "sep": 9,
    "oct": 10,
    "nov": 11,
    "dec": 12,
}

_DOW_NAMES = {
    "sun": 0,
    "mon": 1,
    "tue": 2,
    "wed": 3,
    "thu": 4,
    "fri": 5,
    "sat": 6,
}


def _parse_value(token: str, min_val: int, max_val: int, names: dict[str, int] | None) -> int:
    if not token:
        raise ValueError("Empty cron value")
    lower = token.lower()
    if names and lower in names:
        return names[lower]
    if not token.isdigit():
        raise ValueError(f"Invalid cron value: {token!r}")
    val = int(token)
    if val < min_val or val > max_val:
        raise ValueError(f"Cron value {val} out of range [{min_val}, {max_val}]")
    return val


def _parse_field(
    field: str,
    min_val: int,
    max_val: int,
    names: dict[str, int] | None = None,
    wrap_seven_to_zero: bool = False,
) -> tuple[frozenset[int], bool]:
    """Parse a single cron field into (allowed_values, is_wildcard)."""
    if not field:
        raise ValueError("Empty cron field")

    is_wildcard = field == "*"
    values: set[int] = set()

    for part in field.split(","):
        if not part:
            raise ValueError(f"Empty list item in cron field: {field!r}")

        if "/" in part:
            pieces = part.split("/")
            if len(pieces) != 2 or not pieces[0] or not pieces[1]:
                raise ValueError(f"Invalid step syntax in cron field: {part!r}")
            base, step_str = pieces
            if not step_str.isdigit():
                raise ValueError(f"Invalid step value in cron field: {part!r}")
            step = int(step_str)
            if step <= 0:
                raise ValueError(f"Step must be positive in cron field: {part!r}")
        else:
            base = part
            step = 1

        if base == "*":
            start, end = min_val, max_val
        elif "-" in base:
            bounds = base.split("-")
            if len(bounds) != 2 or not bounds[0] or not bounds[1]:
                raise ValueError(f"Invalid range syntax in cron field: {part!r}")
            start = _parse_value(bounds[0], min_val, max_val, names)
            end = _parse_value(bounds[1], min_val, max_val, names)
            if start > end:
                raise ValueError(f"Range start > end in cron field: {part!r}")
        else:
            val = _parse_value(base, min_val, max_val, names)
            if "/" in part:
                start, end = val, max_val
            else:
                start, end = val, val

        for v in range(start, end + 1, step):
            values.add(0 if (wrap_seven_to_zero and v == 7) else v)

    if not values:
        raise ValueError(f"Cron field produced no values: {field!r}")

    return frozenset(values), is_wildcard


def _next_ge(sorted_vals: list[int], target: int) -> int | None:
    for v in sorted_vals:
        if v >= target:
            return v
    return None


def next_run(expr: str, after: datetime) -> datetime:
    """Return the earliest datetime strictly after `after` matching 5-field cron `expr`."""
    if not isinstance(expr, str):
        raise ValueError("Cron expression must be a string")
    if not isinstance(after, datetime):
        raise ValueError("after must be a datetime instance")

    fields = expr.strip().split()
    if len(fields) != 5:
        raise ValueError(f"Expected 5 cron fields, got {len(fields)}: {expr!r}")

    min_set, _ = _parse_field(fields[0], 0, 59)
    hour_set, _ = _parse_field(fields[1], 0, 23)
    dom_set, dom_wild = _parse_field(fields[2], 1, 31)
    month_set, _ = _parse_field(fields[3], 1, 12, names=_MONTH_NAMES)
    dow_set, dow_wild = _parse_field(fields[4], 0, 7, names=_DOW_NAMES, wrap_seven_to_zero=True)

    minutes = sorted(min_set)
    hours = sorted(hour_set)
    months = sorted(month_set)

    start_dt = after.replace(second=0, microsecond=0) + timedelta(minutes=1)
    year = start_dt.year
    month = start_dt.month
    day = start_dt.day
    hour = start_dt.hour
    minute = start_dt.minute

    max_year = min(after.year + 400, MAXYEAR)

    def _day_matches(y: int, m: int, d: int) -> bool:
        cron_dow = (date(y, m, d).weekday() + 1) % 7
        if dom_wild and dow_wild:
            return True
        if dom_wild:
            return cron_dow in dow_set
        if dow_wild:
            return d in dom_set
        return (d in dom_set) or (cron_dow in dow_set)

    while year <= max_year:
        next_m = _next_ge(months, month)
        if next_m is None:
            year += 1
            month = months[0]
            day = 1
            hour = 0
            minute = 0
            continue
        if next_m != month:
            month = next_m
            day = 1
            hour = 0
            minute = 0

        days_in_m = calendar.monthrange(year, month)[1]
        if day > days_in_m:
            month += 1
            if month > 12:
                year += 1
                month = 1
            day = 1
            hour = 0
            minute = 0
            continue

        if not _day_matches(year, month, day):
            day += 1
            hour = 0
            minute = 0
            continue

        next_h = _next_ge(hours, hour)
        if next_h is None:
            day += 1
            hour = 0
            minute = 0
            continue
        if next_h != hour:
            hour = next_h
            minute = 0

        next_min = _next_ge(minutes, minute)
        if next_min is None:
            hour += 1
            if hour > 23:
                day += 1
                hour = 0
            minute = 0
            continue

        return datetime(year, month, day, hour, next_min, tzinfo=after.tzinfo)

    raise ValueError(f"No matching run time found for cron expression: {expr!r}")
