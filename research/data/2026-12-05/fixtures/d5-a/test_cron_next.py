"""Unit tests for cron_next.py."""

import unittest
from datetime import datetime, timedelta, timezone

from cron_next import next_run


class TestCronNext(unittest.TestCase):
    def test_every_minute_strictly_after(self):
        self.assertEqual(
            next_run("* * * * *", datetime(2026, 5, 10, 14, 30, 0)),
            datetime(2026, 5, 10, 14, 31, 0),
        )
        self.assertEqual(
            next_run("* * * * *", datetime(2026, 5, 10, 14, 30, 45, 123456)),
            datetime(2026, 5, 10, 14, 31, 0),
        )

    def test_step_syntax(self):
        self.assertEqual(
            next_run("*/15 * * * *", datetime(2026, 1, 1, 10, 0, 0)),
            datetime(2026, 1, 1, 10, 15, 0),
        )
        self.assertEqual(
            next_run("*/15 * * * *", datetime(2026, 1, 1, 10, 46, 0)),
            datetime(2026, 1, 1, 11, 0, 0),
        )
        self.assertEqual(
            next_run("0 */6 * * *", datetime(2026, 1, 1, 6, 0, 0)),
            datetime(2026, 1, 1, 12, 0, 0),
        )

    def test_range_list_and_combinations(self):
        self.assertEqual(
            next_run("5-10 * * * *", datetime(2026, 1, 1, 8, 4, 0)),
            datetime(2026, 1, 1, 8, 5, 0),
        )
        self.assertEqual(
            next_run("5-10 * * * *", datetime(2026, 1, 1, 8, 10, 0)),
            datetime(2026, 1, 1, 9, 5, 0),
        )
        self.assertEqual(
            next_run("1,10-15/2,45 * * * *", datetime(2026, 1, 1, 8, 11, 0)),
            datetime(2026, 1, 1, 8, 12, 0),
        )
        self.assertEqual(
            next_run("1,10-15/2,45 * * * *", datetime(2026, 1, 1, 8, 14, 0)),
            datetime(2026, 1, 1, 8, 45, 0),
        )
        self.assertEqual(
            next_run("10/20 * * * *", datetime(2026, 1, 1, 8, 15, 0)),
            datetime(2026, 1, 1, 8, 30, 0),
        )

    def test_day_of_week_and_sunday_0_or_7(self):
        # 2026-01-02 is Friday (cron dow=5), 2026-01-04 is Sunday (cron dow=0/7)
        self.assertEqual(
            next_run("0 9 * * 0", datetime(2026, 1, 2, 10, 0, 0)),
            datetime(2026, 1, 4, 9, 0, 0),
        )
        self.assertEqual(
            next_run("0 9 * * 7", datetime(2026, 1, 2, 10, 0, 0)),
            datetime(2026, 1, 4, 9, 0, 0),
        )
        self.assertEqual(
            next_run("0 9 * * MON-FRI", datetime(2026, 1, 3, 10, 0, 0)),  # Saturday
            datetime(2026, 1, 5, 9, 0, 0),  # Monday
        )

    def test_dom_and_dow_or_semantics(self):
        # Standard cron: when both dom and dow are restricted, either matching triggers
        # 2026-01-01 is Thursday (dow=4).
        # Express: 15th of month OR Monday (dow=1). Next after 2026-01-01 is Monday 2026-01-05.
        self.assertEqual(
            next_run("0 0 15 * 1", datetime(2026, 1, 1, 0, 0, 0)),
            datetime(2026, 1, 5, 0, 0, 0),
        )
        # Next after 2026-01-12 (Monday) is 2026-01-15 (Thursday, dom=15).
        self.assertEqual(
            next_run("0 0 15 * 1", datetime(2026, 1, 12, 0, 0, 0)),
            datetime(2026, 1, 15, 0, 0, 0),
        )

    def test_month_year_rollover_and_leap_year(self):
        self.assertEqual(
            next_run("0 0 1 1 *", datetime(2026, 12, 31, 23, 59, 0)),
            datetime(2027, 1, 1, 0, 0, 0),
        )
        self.assertEqual(
            next_run("0 0 29 2 *", datetime(2026, 1, 1, 0, 0, 0)),
            datetime(2028, 2, 29, 0, 0, 0),
        )
        self.assertEqual(
            next_run("30 12 * JAN,MAR *", datetime(2026, 1, 31, 12, 30, 0)),
            datetime(2026, 3, 1, 12, 30, 0),
        )

    def test_timezone_preserved(self):
        tz = timezone(timedelta(hours=8))
        after = datetime(2026, 6, 1, 12, 0, 0, tzinfo=tz)
        res = next_run("30 12 * * *", after)
        self.assertEqual(res, datetime(2026, 6, 1, 12, 30, 0, tzinfo=tz))
        self.assertEqual(res.tzinfo, tz)

    def test_invalid_expressions_raise_value_error(self):
        invalid_exprs = [
            "",
            "* * * *",
            "* * * * * *",
            "60 * * * *",
            "* 24 * * *",
            "* * 0 * *",
            "* * 32 * *",
            "* * * 0 *",
            "* * * 13 *",
            "* * * * 8",
            "*/0 * * * *",
            "*/-2 * * * *",
            "5-2 * * * *",
            "1- * * * *",
            "-5 * * * *",
            "1,,2 * * * *",
            ",1 * * * *",
            "1, * * * *",
            "abc * * * *",
            "0 0 31 2 *",  # Feb 31 never exists
        ]
        after = datetime(2026, 1, 1, 0, 0, 0)
        for expr in invalid_exprs:
            with self.subTest(expr=expr):
                with self.assertRaises(ValueError):
                    next_run(expr, after)


if __name__ == "__main__":
    unittest.main()
