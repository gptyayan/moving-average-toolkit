"""Command-line interface for moving-average-toolkit."""

from __future__ import annotations

import argparse
import csv
import sys

from .core import UNITS, convert_period, disparity_rate, latest_sma, monthly_line


def _read_closes(path: str, column: str) -> list[float]:
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or column not in reader.fieldnames:
            raise SystemExit(
                f"column {column!r} not found in {path} "
                f"(columns: {reader.fieldnames})"
            )
        closes = []
        for row in reader:
            raw = (row[column] or "").strip().replace(",", "")
            if raw:
                closes.append(float(raw))
    if not closes:
        raise SystemExit(f"no numeric values found in column {column!r} of {path}")
    return closes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ma-toolkit",
        description="Moving-average period conversion and SMA calculations.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_convert = sub.add_parser(
        "convert", help="Convert a period between day/week/month/year."
    )
    p_convert.add_argument("value", type=float)
    p_convert.add_argument("from_unit", choices=UNITS)
    p_convert.add_argument("to_unit", choices=UNITS)
    p_convert.add_argument(
        "--basis",
        choices=("calendar", "trading"),
        default="calendar",
        help="calendar: 52 weeks/year; trading: 252 trading days/year",
    )

    p_sma = sub.add_parser("sma", help="Latest SMA from a CSV of closes.")
    p_sma.add_argument("csv_path")
    p_sma.add_argument("--period", type=int, required=True)
    p_sma.add_argument("--column", default="close")

    p_monthly = sub.add_parser(
        "monthly",
        help="Monthly line (default 5-month) from a CSV of monthly closes, "
        "including the current month.",
    )
    p_monthly.add_argument("csv_path")
    p_monthly.add_argument("--months", type=int, default=5)
    p_monthly.add_argument("--column", default="close")

    p_disparity = sub.add_parser(
        "disparity", help="Disparity rate of a price vs its moving average."
    )
    p_disparity.add_argument("price", type=float)
    p_disparity.add_argument("average", type=float)

    args = parser.parse_args(argv)

    try:
        if args.command == "convert":
            result = convert_period(
                args.value, args.from_unit, args.to_unit, basis=args.basis
            )
            print(f"{args.value:g} {args.from_unit} = {result:.4f} {args.to_unit}")
        elif args.command == "sma":
            closes = _read_closes(args.csv_path, args.column)
            value = latest_sma(closes, args.period)
            print(f"SMA{args.period} = {value:.4f} (latest close {closes[-1]:.4f})")
        elif args.command == "monthly":
            closes = _read_closes(args.csv_path, args.column)
            value = monthly_line(closes, args.months)
            rate = disparity_rate(closes[-1], value)
            print(
                f"{args.months}-month line = {value:.4f} "
                f"(latest close {closes[-1]:.4f}, disparity {rate:+.2f}%)"
            )
        elif args.command == "disparity":
            rate = disparity_rate(args.price, args.average)
            print(f"disparity = {rate:+.2f}%")
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
