"""Stage 2: daily revenue, average daily revenue, a random split of the days,
and revenue by product.

In:  data/processed/sales.csv
Out: reports/results.csv   (every number, as section, name, value)
     reports/takeaway.txt  (the one-line conclusion, written from the numbers)
"""
from pathlib import Path

import pandas as pd

SEED = 5110  # fixed seed: the same "random" split on every run
IN = Path("data/processed/sales.csv")
OUT_DIR = Path("reports")

df = pd.read_csv(IN)

# Daily revenue first, then its average. In the original notebook the average
# was printed one cell before it was computed.
daily = df.groupby("date")["revenue"].sum()
avg_daily = daily.mean()

# Random 50/50 split of the DAYS (10 days -> 5 and 5), not of the rows.
shuffled_days = daily.sample(frac=1, random_state=SEED)
half = len(shuffled_days) // 2
group_a = shuffled_days.iloc[:half]
group_b = shuffled_days.iloc[half:]

by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)

rows = (
    [("daily_revenue", date, value) for date, value in daily.items()]
    + [("summary", "average_daily_revenue", avg_daily)]
    + [("split", "group_a_days", " ".join(sorted(group_a.index)))]
    + [("split", "group_b_days", " ".join(sorted(group_b.index)))]
    + [("split", "group_a_mean_daily_revenue", group_a.mean())]
    + [("split", "group_b_mean_daily_revenue", group_b.mean())]
    + [("revenue_by_product", product, value) for product, value in by_product.items()]
)
results = pd.DataFrame(rows, columns=["section", "name", "value"])
results["value"] = results["value"].map(lambda v: f"{v:.2f}" if isinstance(v, float) else v)

OUT_DIR.mkdir(parents=True, exist_ok=True)
results.to_csv(OUT_DIR / "results.csv", index=False)

top, bottom = by_product.index[0], by_product.index[-1]
takeaway = (
    f"{top} brings in the most total revenue (${by_product.iloc[0]:.2f}); "
    f"{bottom} brings in the least (${by_product.iloc[-1]:.2f}).\n"
)
(OUT_DIR / "takeaway.txt").write_text(takeaway)

print(f"Average daily revenue: ${avg_daily:.2f}")
print(f"Group A mean daily revenue: {group_a.mean():.2f}")
print(f"Group B mean daily revenue: {group_b.mean():.2f}")
print(takeaway, end="")
