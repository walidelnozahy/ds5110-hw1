"""Stage 1: read the raw sales file and add a revenue column.

In:  data/raw/coffee_sales.csv  (never changed)
Out: data/processed/sales.csv
"""
from pathlib import Path

import pandas as pd

# Paths are relative to the project folder, so they work on any machine.
RAW = Path("data/raw/coffee_sales.csv")
OUT = Path("data/processed/sales.csv")

df = pd.read_csv(RAW)
df["revenue"] = df["quantity"] * df["unit_price"]

# git does not keep empty folders, so the script makes its own.
OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False)
print(f"{OUT}: {len(df)} rows")
