import unittest

from ma_toolkit import (
    convert_period,
    disparity_rate,
    latest_sma,
    monthly_line,
    sma,
)


class ConvertPeriodTest(unittest.TestCase):
    def test_five_months_to_weeks_calendar(self):
        # 5 months x 52 weeks / 12 months = 21.6667 weeks, so a 22-week
        # line is the usual weekly-chart stand-in for a 5-month line.
        self.assertAlmostEqual(convert_period(5, "month", "week"), 21.6667, places=4)

    def test_five_months_to_weeks_trading(self):
        # 5 months = 105 trading days = 21 trading weeks.
        self.assertEqual(convert_period(5, "month", "week", basis="trading"), 21.0)

    def test_five_years_to_months(self):
        self.assertEqual(convert_period(5, "year", "month"), 60.0)

    def test_five_years_to_weeks(self):
        self.assertEqual(convert_period(5, "year", "week"), 260.0)

    def test_two_hundred_weeks_to_years(self):
        self.assertAlmostEqual(convert_period(200, "week", "year"), 3.8462, places=4)

    def test_round_trip(self):
        weeks = convert_period(5, "month", "week")
        self.assertAlmostEqual(convert_period(weeks, "week", "month"), 5.0)

    def test_invalid_unit(self):
        with self.assertRaises(ValueError):
            convert_period(5, "month", "fortnight")

    def test_invalid_basis(self):
        with self.assertRaises(ValueError):
            convert_period(5, "month", "week", basis="lunar")


class SmaTest(unittest.TestCase):
    def test_sma_series(self):
        self.assertEqual(sma([1, 2, 3, 4, 5], 3), [None, None, 2.0, 3.0, 4.0])

    def test_latest_sma(self):
        self.assertEqual(latest_sma([10, 20, 30, 40], 2), 35.0)

    def test_latest_sma_not_enough_data(self):
        with self.assertRaises(ValueError):
            latest_sma([10, 20], 5)


class MonthlyLineTest(unittest.TestCase):
    def test_includes_current_month(self):
        # August..December closes; December is the current month.
        closes = [100, 110, 120, 130, 140]
        self.assertEqual(monthly_line(closes, 5), 120.0)

    def test_uses_only_recent_months(self):
        closes = [50, 100, 110, 120, 130, 140]
        self.assertEqual(monthly_line(closes, 5), 120.0)


class DisparityTest(unittest.TestCase):
    def test_above_average(self):
        self.assertAlmostEqual(disparity_rate(110, 100), 10.0)

    def test_below_average(self):
        self.assertAlmostEqual(disparity_rate(90, 100), -10.0)

    def test_zero_average(self):
        with self.assertRaises(ValueError):
            disparity_rate(100, 0)


if __name__ == "__main__":
    unittest.main()
