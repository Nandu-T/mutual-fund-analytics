import pandas as pd
import os

fm = pd.read_csv("data/raw/01_fund_master.csv")
nav = pd.read_csv("data/raw/02_nav_history.csv")

# 1. Sub-category fix
fm["sub_category"] = fm["sub_category"].replace({"Index/ETF": "Index"})

# 2. Date convert
nav["date"] = pd.to_datetime(nav["date"], errors="coerce")

# 3. Checks
print("Null dates:", nav["date"].isna().sum())
print("Null nav:", nav["nav"].isna().sum())
print("NAV <= 0:", (nav["nav"] <= 0).sum())
print("Duplicates:", nav.duplicated(["amfi_code", "date"]).sum())

# 4. Reverse check
orphans = set(nav["amfi_code"]) - set(fm["amfi_code"])
print("Codes in nav but not in fund_master:", orphans or "None")

# 5. Clean
nav = nav.dropna(subset=["date", "nav"])
nav = nav[nav["nav"] > 0]
nav = nav.drop_duplicates(["amfi_code", "date"])
nav = nav.sort_values(["amfi_code", "date"])

# 6. Save
os.makedirs("data/processed", exist_ok=True)
fm.to_csv("data/processed/fund_master_clean.csv", index=False)
nav.to_csv("data/processed/nav_history_clean.csv", index=False)
print("Saved. Rows:", len(fm), len(nav))