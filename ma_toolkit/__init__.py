"""moving-average-toolkit: period conversion and SMA calculations."""

from .core import (
    UNITS,
    convert_period,
    disparity_rate,
    latest_sma,
    monthly_line,
    sma,
)

__version__ = "0.1.0"

__all__ = [
    "UNITS",
    "convert_period",
    "disparity_rate",
    "latest_sma",
    "monthly_line",
    "sma",
    "__version__",
]
