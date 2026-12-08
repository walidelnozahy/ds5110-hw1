"""Stage 3: bar chart of revenue by product.

In:  reports/results.csv
Out: reports/revenue_by_product.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw to a file only, no window, so it runs anywhere
import matplotlib.pyplot as plt
import pandas as pd

IN = Path("reports/results.csv")
OUT = Path("reports/revenue_by_product.png")

results = pd.read_csv(IN)
by_product = results[results["section"] == "revenue_by_product"]
by_product = by_product.set_index("name")["value"].astype(float).sort_index()

by_product.plot(kind="bar")
plt.xlabel("product")
plt.ylabel("Total revenue ($)")
plt.title("Revenue by product")
plt.tight_layout()
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT)
print(f"{OUT} saved")
