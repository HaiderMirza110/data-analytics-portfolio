# Catalog Data Quality, Stockout Risk & Automation Audit

- **Core Question:** Which product categories and SKUs experience the highest rate of missing or duplicate attributes and stockout delays, and how much manual review time can automated validation rules save?
- **Business Benefit:** Reduce listing rejections, prevent revenue loss from stockouts, and cut hours spent on manual spreadsheet checks.
- **Analysis Type:** Descriptive (historical error/missing-data rates, stockout frequency) -> Prescriptive (automated reorder/validation rules).
- **Schema (Sample/Anonymized Only):** `sku_id`, `category`, `stock_qty`, `lead_time_days`, `price`, `attr_complete_flag`, `updated_at`.
- **Data Sources:** Kaggle public retail datasets, UCI Online Retail Dataset, synthetic CSVs.
- **Privacy Rule:** Zero raw internal exports, PII, or proprietary pricing/supplier sheets in Git.
