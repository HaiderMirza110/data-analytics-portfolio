"""Generate a synthetic product catalog (fictional SKUs, no real data).

Usage: python scripts/generate_synthetic_data.py
Writes data/synthetic_catalog.csv. A fixed seed makes the file reproducible.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
N_ROWS = 600
CATEGORIES = {
    # category: (price low, price high, missing-attribute rate, stockout rate)
    "Hand Tools": (8, 60, 0.10, 0.08),
    "Garden": (12, 120, 0.18, 0.15),
    "Lighting": (6, 90, 0.12, 0.10),
    "Storage": (10, 150, 0.25, 0.20),
    "Safety Gear": (5, 70, 0.08, 0.06),
}
START = date(2026, 1, 1)

rows = []
for i in range(1, N_ROWS + 1):
    cat = random.choice(list(CATEGORIES))
    lo, hi, miss_rate, out_rate = CATEGORIES[cat]
    sku = f"SKU-{i:04d}"
    stock = 0 if random.random() < out_rate else random.randint(1, 250)
    lead = random.choice([3, 5, 7, 10, 14, 21, 30])
    price = round(random.uniform(lo, hi), 2)
    complete = 0 if random.random() < miss_rate else 1
    updated = START + timedelta(days=random.randint(0, 330))
    rows.append([sku, cat, stock, lead, price, complete, updated.isoformat()])

# Inject a few deliberate quality problems so the checks have something to find.
for _ in range(12):  # duplicate SKUs
    rows.append(list(random.choice(rows)))
for r in random.sample(rows, 8):  # missing price
    r[4] = ""
for r in random.sample(rows, 6):  # impossible negative stock
    r[2] = -random.randint(1, 20)

out = Path(__file__).resolve().parent.parent / "data" / "synthetic_catalog.csv"
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sku_id", "category", "stock_qty", "lead_time_days", "price",
                "attr_complete_flag", "updated_at"])
    w.writerows(rows)
print(f"wrote {len(rows)} rows to {out}")
