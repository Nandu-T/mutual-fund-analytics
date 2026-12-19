import pandas as pd
import numpy as np

fm = pd.read_csv("data/processed/fund_master_clean.csv")
nav = pd.read_csv("data/processed/nav_history_clean.csv", parse_dates=["date"])

nav = nav.sort_values(["amfi_code", "date"])
nav["daily_return"] = nav.groupby("amfi_code")["nav"].pct_change()

rows = []
for code, g in nav.groupby("amfi_code"):
    years = (g["date"].iloc[-1] - g["date"].iloc[0]).days / 365.25
    cagr = (g["nav"].iloc[-1] / g["nav"].iloc[0]) ** (1 / years) - 1
    vol = g["daily_return"].std() * np.sqrt(252)
    sharpe = (cagr - 0.065) / vol if vol > 0 else np.nan
    rows.append({"amfi_code": code, "cagr": cagr, "volatility": vol, "sharpe": sharpe})

metrics = pd.DataFrame(rows).merge(fm, on="amfi_code")
metrics.to_csv("data/processed/fund_metrics.csv", index=False)

print(metrics.sort_values("cagr", ascending=False).head(5)[["amfi_code", "sub_category", "cagr", "volatility", "sharpe"]])