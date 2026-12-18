import glob
import os
import pandas as pd

RAW_DIR = "data/raw"
dfs = {}

for path in sorted(glob.glob(os.path.join(RAW_DIR, "*.csv"))):
    name = os.path.splitext(os.path.basename(path))[0]
    df = pd.read_csv(path)
    dfs[name] = df

    print("=" * 60)
    print(f"FILE: {name}")
    print("Shape:", df.shape)
    print("\nDtypes:\n", df.dtypes)
    print("\nHead:\n", df.head())

    # quick anomaly checks
    nulls = df.isnull().sum()
    nulls = nulls[nulls > 0]
    print("\nNull values:\n", nulls if not nulls.empty else "None")
    print("Duplicate rows:", df.duplicated().sum())

print("\nLoaded", len(dfs), "datasets")