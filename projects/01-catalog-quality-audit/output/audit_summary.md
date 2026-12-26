# Audit Summary (synthetic data)

- Rows checked: **612**
- Rows with at least one problem: **103** (16.8%)

## Problems by rule
| Rule | Rows |
|---|---|
| incomplete_attributes | 79 |
| duplicate_sku | 12 |
| missing_price | 8 |
| negative_stock | 6 |

## By category (worst incomplete rate first)
| Category | Rows | Incomplete % | Stockout % | Avg lead (days) |
|---|---|---|---|---|
| Storage | 140 | 21.4 | 27.9 | 11.7 |
| Garden | 120 | 12.5 | 19.2 | 13.2 |
| Safety Gear | 118 | 11.9 | 5.1 | 12.8 |
| Hand Tools | 123 | 11.4 | 5.7 | 13.8 |
| Lighting | 111 | 5.4 | 7.2 | 12.0 |

## Estimated review time (assumption-based)
- Manual check of every row at 0.5 min/row: about **5.1 h**
- Automated rules plus fixing only flagged rows at 2.0 min/row: about **3.4 h**
- These minute values are assumptions for illustration, not measurements.
