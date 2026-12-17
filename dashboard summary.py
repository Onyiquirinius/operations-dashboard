"""Branch delivery performance summary.

Reads the sample delivery data and prints shipments, on-time rate and
average delivery cost per shipment for each branch.
"""

import csv
from collections import defaultdict

DATA_FILE = "delivery performance sample data.csv"
TARGET_ON_TIME = 95.0


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def summarise(rows):
    totals = defaultdict(lambda: {"shipments": 0, "on_time": 0, "cost": 0})
    for row in rows:
        branch = row["branch"]
        totals[branch]["shipments"] += int(row["shipments"])
        totals[branch]["on_time"] += int(row["on_time"])
        totals[branch]["cost"] += int(row["delivery_cost_ngn"])
    return totals


def main():
    rows = load_rows(DATA_FILE)
    totals = summarise(rows)
    print("Branch performance summary (12 weeks)")
    print(f"{'Branch':<16}{'Shipments':>10}{'On-time %':>11}{'Avg cost/shipment':>20}  Status")
    for branch, data in sorted(totals.items()):
        rate = data["on_time"] / data["shipments"] * 100
        avg_cost = data["cost"] / data["shipments"]
        status = "On target" if rate >= TARGET_ON_TIME else "Below target"
        print(f"{branch:<16}{data['shipments']:>10}{rate:>11.1f}{avg_cost:>20,.0f}  {status}")


if __name__ == "__main__":
    main()
