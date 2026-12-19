# Data Quality Summary

- fund_master: 40 funds, 10 fund houses, 2 categories (Debt, Equity), 12 sub-categories
- nav_history: 46,000 rows
- AMFI code check: all fund_master codes exist in nav_history and vice versa (no orphans)
- Null dates: 0, null NAV: 0, NAV <= 0: 0, duplicate (amfi_code, date): 0
- Anomaly: sub_category had "Index" and "Index/ETF" for the same type; standardised to "Index"