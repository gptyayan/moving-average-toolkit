"""Core calculations for moving-average-toolkit.

Two things retail investors constantly need and constantly get slightly wrong:

1. Converting a moving-average period between chart timeframes
   (for example, a 5-month line expressed on a weekly chart).
2. Computing a simple moving average and the disparity rate against it,
   including the "5-month line" convention of averaging the most recent
   five monthly closes *including* the current, still-forming month.
"""

from __future__ import annotations

from collections.abc import Sequence

# How many of each unit fit in one year, under two conventions.
# Calendar basis: 12 months, 52 weeks, 365.25 days per year.
# Trading basis: 252 trading days per year, 5 per week, 21 per month.
_UNITS_PER_YEAR = {
    "calendar": {
        "day": 365.25,
        "week": 52.0,
        "month": 12.0,
        "year": 1.0,
    },
    "trading": {
        "day": 252.0,
        "week": 252.0 / 5.0,
        "month": 12.0,
        "year": 1.0,
    },
}

UNITS = ("day", "week", "month", "year")


def convert_period(
    value: float,
    from_unit: str,
    to_unit: str,
    basis: str = "calendar",
) -> float:
    """Convert a period length between chart timeframes.

    Examples:
        >>> round(convert_period(5, "month", "week"), 4)
        21.6667
        >>> convert_period(5, "year", "month")
        60.0
        >>> convert_period(5, "month", "week", basis="trading")
        21.0
    """
    if basis not in _UNITS_PER_YEAR:
        raise ValueError(f"basis must be one of {sorted(_UNITS_PER_YEAR)}, got {basis!r}")
    table = _UNITS_PER_YEAR[basis]
    for unit in (from_unit, to_unit):
        if unit not in table:
            raise ValueError(f"unit must be one of {UNITS}, got {unit!r}")
    if value <= 0:
        raise ValueError("value must be positive")
    years = value / table[from_unit]
    return years * table[to_unit]


def sma(values: Sequence[float], period: int) -> list[float | None]:
    """Simple moving average series, aligned with the input.

    The first ``period - 1`` entries are ``None`` because a full window
    is not available yet.
    """
    if period <= 0:
        raise ValueError("period must be positive")
    result: list[float | None] = []
    window_sum = 0.0
    for i, value in enumerate(values):
        window_sum += value
        if i >= period:
            window_sum -= values[i - period]
        if i >= period - 1:
            result.append(window_sum / period)
        else:
            result.append(None)
    return result


def latest_sma(values: Sequence[float], period: int) -> float:
    """The most recent simple moving average value."""
    if len(values) < period:
        raise ValueError(
            f"need at least {period} values for a {period}-period average, "
            f"got {len(values)}"
        )
    return sum(values[-period:]) / period


def monthly_line(monthly_closes: Sequence[float], months: int = 5) -> float:
    """Average of the most recent ``months`` monthly closes.

    The current, still-forming month is included, so during December the
    5-month line is the average of the August through December closes,
    with December's value being the latest close so far.
    """
    return latest_sma(monthly_closes, months)


def disparity_rate(price: float, average: float) -> float:
    """How far ``price`` sits from its moving average, in percent.

    Positive means the price is above the average, negative below it.
    """
    if average == 0:
        raise ValueError("average must not be zero")
    return (price / average - 1.0) * 100.0
