import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

days = 60
start_date = datetime(2026, 10, 1)
records = []

categories = {
    "Beverages": (12000, 1800, 0.22),
    "Snacks & Dry Goods": (15000, 2200, 0.25),
    "Household & Personal Care": (9500, 1400, 0.28),
    "Frozen & Dairy": (8000, 1100, 0.20),
}

for i in range(days):
    current_date = (start_date + timedelta(days=i)).strftime("%Y-%m-%d")
    for cat, (base_rev, std_rev, base_margin) in categories.items():
        revenue = max(1000, np.random.normal(base_rev, std_rev))
        transactions = int(revenue / np.random.uniform(140, 180))
        margin_pct = np.random.normal(base_margin, 0.02)

        # Inject two realistic operational anomalies for the ML model to catch
        if i == 57 and cat == "Beverages":
            revenue = 3100.0  # Sharp revenue drop (stockout / POS sync issue)
        if i == 58 and cat == "Snacks & Dry Goods":
            margin_pct = 0.06  # Margin leak (pricing error / unrecorded shrinkage)

        cogs = revenue * (1 - margin_pct)
        records.append({
            "date": current_date,
            "category": cat,
            "transactions": transactions,
            "gross_revenue": round(revenue, 2),
            "cogs": round(cogs, 2),
            "net_margin_pct": round(margin_pct * 100, 2)
        })

df = pd.DataFrame(records)
df.to_csv("pos_sales_data.csv", index=False)
print(f"Generated {len(df)} POS records in pos_sales_data.csv")