"""Recalculate the signed percentage change for each reported price pair."""

import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

SOURCE = Path(__file__).with_name("price-changes-2026-11.csv")
PERCENT_PRECISION = Decimal("0.01")


def main():
    mismatches = []
    with SOURCE.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            old = Decimal(row["old_amount"])
            new = Decimal(row["new_amount"])
            change = (100 * (new - old) / old).quantize(
                PERCENT_PRECISION, rounding=ROUND_HALF_UP,
            )
            label = f'{row["tool"]} | {row["plan"]} | {row["basis"]}'
            print(f"{label} | {change:+.2f}%")
            reported = Decimal(row["change_pct"])
            if change != reported:
                mismatches.append(f"{label}: CSV {reported}, calculated {change}")
    if mismatches:
        raise SystemExit("Percentage mismatches\n" + "\n".join(mismatches))


if __name__ == "__main__":
    main()
