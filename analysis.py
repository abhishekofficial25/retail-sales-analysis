"""
Retail Sales Analysis - Python project
Dataset: synthetic sample data created for learning and portfolio practice.
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE / "retail_sales.csv"
OUT = BASE / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df = df.drop_duplicates()
df = df.dropna(subset=["Order_Date", "Category", "Revenue_INR"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# Key performance indicators
total_revenue = df["Revenue_INR"].sum()
total_orders = df["Order_ID"].nunique()
avg_order_value = total_revenue / total_orders if total_orders else 0
total_units = df["Quantity"].sum()

print("RETAIL SALES ANALYSIS")
print("---------------------")
print(f"Total revenue: Rs. {total_revenue:,.2f}")
print(f"Total orders: {total_orders:,}")
print(f"Average order value: Rs. {avg_order_value:,.2f}")
print(f"Units sold: {total_units:,}")

# Grouped analysis
monthly = df.groupby("Month", as_index=False)["Revenue_INR"].sum()
category = df.groupby("Category", as_index=False)["Revenue_INR"].sum().sort_values("Revenue_INR", ascending=False)
region = df.groupby("Region", as_index=False)["Revenue_INR"].sum().sort_values("Revenue_INR", ascending=False)
channel = df.groupby("Sales_Channel", as_index=False)["Revenue_INR"].sum()

monthly.to_csv(OUT/"monthly_revenue.csv", index=False)
category.to_csv(OUT/"category_revenue.csv", index=False)
region.to_csv(OUT/"region_revenue.csv", index=False)
channel.to_csv(OUT/"channel_revenue.csv", index=False)

# Charts
plt.figure(figsize=(10, 5))
plt.plot(monthly["Month"], monthly["Revenue_INR"], marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUT/"monthly_revenue.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(category["Category"], category["Revenue_INR"])
plt.title("Revenue by Product Category")
plt.xlabel("Category")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig(OUT/"category_revenue.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(region["Region"], region["Revenue_INR"])
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig(OUT/"region_revenue.png", dpi=150)
plt.close()

# Automatically generated observations
best_category = category.iloc[0]
best_region = region.iloc[0]
best_channel = channel.sort_values("Revenue_INR", ascending=False).iloc[0]
best_month = monthly.sort_values("Revenue_INR", ascending=False).iloc[0]

insights = f"""RETAIL SALES ANALYSIS - OBSERVATIONS
Dataset: synthetic sample data for portfolio practice.

1. Highest revenue category: {best_category['Category']} (Rs. {best_category['Revenue_INR']:,.2f})
2. Highest revenue region: {best_region['Region']} (Rs. {best_region['Revenue_INR']:,.2f})
3. Highest revenue channel: {best_channel['Sales_Channel']} (Rs. {best_channel['Revenue_INR']:,.2f})
4. Highest revenue month: {best_month['Month']} (Rs. {best_month['Revenue_INR']:,.2f})

KPIs
- Total revenue: Rs. {total_revenue:,.2f}
- Unique orders: {total_orders:,}
- Average order value: Rs. {avg_order_value:,.2f}
- Units sold: {total_units:,}

Note: These findings describe only the generated practice dataset. They are not real company results.
"""
(OUT/"insights.txt").write_text(insights, encoding="utf-8")
print(f"\nFiles saved in: {OUT}")
print("Open outputs/insights.txt and the PNG charts to review the results.")
