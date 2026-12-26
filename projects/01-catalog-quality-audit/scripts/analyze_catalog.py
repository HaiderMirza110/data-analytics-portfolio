"""Descriptive audit + validation rules on the synthetic catalog (stdlib only).

Usage: python scripts/analyze_catalog.py
Reads data/synthetic_catalog.csv, writes output/audit_by_category.csv,
output/flagged_rows.csv and output/audit_summary.md.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "synthetic_catalog.csv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

# ASSUMPTIONS (illustrative, not measured): minutes of manual review per row
# if checked by eye in a spreadsheet, and minutes per flagged row to fix.
MIN_PER_ROW_MANUAL = 0.5
MIN_PER_FLAGGED_FIX = 2.0


def read_rows():
    with SRC.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def validate(row, seen):
    """Return a list of rule names this row breaks."""
    problems = []
    if row["sku_id"] in seen:
        problems.append("duplicate_sku")
    if row["price"].strip() == "":
        problems.append("missing_price")
    try:
        if int(row["stock_qty"]) < 0:
            problems.append("negative_stock")
    except ValueError:
        problems.append("bad_stock")
    if row["attr_complete_flag"] == "0":
        problems.append("incomplete_attributes")
    return problems


def main():
    rows = read_rows()
    seen, flagged, rule_counts = set(), [], Counter()
    by_cat = defaultdict(lambda: {"rows": 0, "incomplete": 0, "stockout": 0, "lead": []})

    for r in rows:
        probs = validate(r, seen)
        seen.add(r["sku_id"])
        for p in probs:
            rule_counts[p] += 1
        if probs:
            flagged.append({**r, "problems": ";".join(probs)})
        c = by_cat[r["category"]]
        c["rows"] += 1
        c["incomplete"] += r["attr_complete_flag"] == "0"
        try:
            if int(r["stock_qty"]) == 0:
                c["stockout"] += 1
        except ValueError:
            pass
        c["lead"].append(int(r["lead_time_days"]))

    with (OUT / "audit_by_category.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["category", "rows", "incomplete_pct", "stockout_pct", "avg_lead_days"])
        for cat, c in sorted(by_cat.items(), key=lambda kv: -kv[1]["incomplete"] / kv[1]["rows"]):
            w.writerow([cat, c["rows"], round(100 * c["incomplete"] / c["rows"], 1),
                        round(100 * c["stockout"] / c["rows"], 1),
                        round(sum(c["lead"]) / len(c["lead"]), 1)])

    with (OUT / "flagged_rows.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) + ["problems"])
        w.writeheader()
        w.writerows(flagged)

    total = len(rows)
    manual_h = total * MIN_PER_ROW_MANUAL / 60
    auto_h = len(flagged) * MIN_PER_FLAGGED_FIX / 60
    lines = [
        "# Audit Summary (synthetic data)",
        "",
        f"- Rows checked: **{total}**",
        f"- Rows with at least one problem: **{len(flagged)}** ({100 * len(flagged) / total:.1f}%)",
        "",
        "## Problems by rule",
        "| Rule | Rows |",
        "|---|---|",
    ]
    for rule, n in rule_counts.most_common():
        lines.append(f"| {rule} | {n} |")
    lines += [
        "",
        "## By category (worst incomplete rate first)",
        "| Category | Rows | Incomplete % | Stockout % | Avg lead (days) |",
        "|---|---|---|---|---|",
    ]
    with (OUT / "audit_by_category.csv").open(encoding="utf-8") as f:
        for rec in list(csv.reader(f))[1:]:
            lines.append("| " + " | ".join(rec) + " |")
    lines += [
        "",
        "## Estimated review time (assumption-based)",
        f"- Manual check of every row at {MIN_PER_ROW_MANUAL} min/row: about **{manual_h:.1f} h**",
        f"- Automated rules plus fixing only flagged rows at {MIN_PER_FLAGGED_FIX} min/row: about **{auto_h:.1f} h**",
        "- These minute values are assumptions for illustration, not measurements.",
        "",
    ]
    (OUT / "audit_summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
