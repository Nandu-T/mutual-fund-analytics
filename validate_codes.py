import pandas as pd

fm = pd.read_csv("data/raw/01_fund_master.csv")
nav = pd.read_csv("data/raw/02_nav_history.csv")
print("fund_master cols:", fm.columns.tolist())
print("nav_history cols:", nav.columns.tolist())

code = [c for c in fm.columns if "code" in c.lower()][0]
print("Using column:", code)

for col in ["fund_house", "category", "sub_category", "risk_grade"]:
    if col in fm.columns:
        print(f"\n{col}: {fm[col].nunique()} unique")
        print(sorted(fm[col].dropna().unique()))

missing = set(fm[code]) - set(nav[code])
print("\nCodes in fund_master but not in nav_history:", missing or "None")
