import requests
import pandas as pd
import os

# Day 1 - Live NAV Fetch from mfapi.in
schemes = {
    "125497": "HDFC Top 100 Direct",
    "119551": "SBI Bluechip",
    "120503": "ICICI Bluechip",
    "118632": "Nippon Large Cap",
    "119092": "Axis Bluechip",
    "120841": "Kotak Bluechip"
}

os.makedirs("data/raw", exist_ok=True)
all_rows = []

for code, name in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    print(f"Fetching {name} ({code})...")
    try:
        r = requests.get(url, timeout=20)
        r.raise_for_status()
        data = r.json()
        meta = data.get("meta", {})
        nav_list = data.get("data", [])

        for item in nav_list:
            all_rows.append({
                "scheme_code": code,
                "scheme_name": meta.get("scheme_name", name),
                "fund_house": meta.get("fund_house"),
                "category": meta.get("scheme_category"),
                "date": item.get("date"),
                "nav": item.get("nav")
            })
        print(f"  OK - {name} - Latest NAV: {nav_list[0]['nav']} on {nav_list[0]['date']}")
    except Exception as e:
        print(f"  FAILED - {name}: {e}")

df = pd.DataFrame(all_rows)
df.to_csv("data/raw/live_nav_6_schemes.csv", index=False)
print("\nSaved to data/raw/live_nav_6_schemes.csv")
print(df.head(10))
print(f"Total rows: {len(df)}")