"""Generate a deterministic, deliberately messy orders extract.

Simulates a system-of-record export with the data-quality problems a real
pipeline must handle: exact duplicates, unparseable dates, null prices,
non-positive quantities, and inconsistent product-name casing.

Usage:
    python -m fabric_tools.generate_data --out data/orders_raw.csv
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import random
from pathlib import Path

PRODUCTS = [
    "Widget", "Gadget", "Gizmo", "Doohickey", "Thingamajig",
    "Flange", "Sprocket", "Widget", "widget", "WIDGET",
]
PRICES = {
    "widget": 64.99, "gadget": 12.50, "gizmo": 199.00,
    "doohickey": 7.25, "thingamajig": 45.00, "flange": 3.10,
    "sprocket": 88.80,
}
HEADER = ["order_id", "order_date", "product", "qty", "unit_price"]


def generate_orders(rows: int = 5000, seed: int = 42) -> list[list]:
    """Return deterministic messy rows (base set + planted defects)."""
    rng = random.Random(seed)
    base = dt.date(2026, 1, 1)

    out: list[list] = []
    for i in range(rows):
        d = base + dt.timedelta(days=rng.randint(0, 330))
        p = rng.choice(PRODUCTS)
        q = rng.randint(1, 10)
        price = PRICES.get(p.lower()) or round(rng.uniform(5, 500), 2)
        out.append([f"1000{i:04d}", d.isoformat(), p, q, price])

    # Plant defects: duplicates, bad dates, null prices, bad quantities.
    for _ in range(150):
        out.append(list(rng.choice(out)))
    for _ in range(80):
        r = list(rng.choice(out))
        r[1] = rng.choice(["not-a-date", "2026-13-45", "", "31/32/2026"])
        out.append(r)
    for _ in range(60):
        r = list(rng.choice(out))
        r[4] = ""
        out.append(r)
    for _ in range(40):
        r = list(rng.choice(out))
        r[3] = rng.choice([0, -1, -5])
        out.append(r)

    rng.shuffle(out)
    return out


def write_csv(rows: list[list], path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)
    return path


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate the messy orders extract.")
    ap.add_argument("--out", default="data/orders_raw.csv")
    ap.add_argument("--rows", type=int, default=5000)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    rows = generate_orders(rows=args.rows, seed=args.seed)
    path = write_csv(rows, args.out)
    print(f"wrote {len(rows)} rows -> {path}")


if __name__ == "__main__":
    main()
