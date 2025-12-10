import pandas as pd
import numpy as np

# 1) LOAD THE DATA
df = pd.read_csv("sales.csv")

# Make sure columns are correct
# print(df.head())

# 2) BASIC CLEANUP & PREP

# Convert date column to real datetime
df["date"] = pd.to_datetime(df["date"])

# Compute revenue for each row
df["revenue"] = df["quantity"] * df["price_per_unit"]

# 3) GLOBAL METRICS

total_revenue = df["revenue"].sum()
avg_revenue_per_sale = df["revenue"].mean()
total_quantity_sold = df["quantity"].sum()

print("===== OVERALL SALES SUMMARY =====")
print(f"Total Revenue: ₹{total_revenue:.2f}")
print(f"Average Revenue per Sale: ₹{avg_revenue_per_sale:.2f}")
print(f"Total Items Sold: {total_quantity_sold}")
print()

# 4) DAILY REVENUE

daily_revenue = df.groupby("date")["revenue"].sum().reset_index()

print("===== DAILY REVENUE =====")
for _, row in daily_revenue.iterrows():
    print(f"{row['date'].date()} → ₹{row['revenue']:.2f}")
print()

# Best and worst days
best_day_idx = np.argmax(daily_revenue["revenue"].values)
worst_day_idx = np.argmin(daily_revenue["revenue"].values)

best_day = daily_revenue.iloc[best_day_idx]
worst_day = daily_revenue.iloc[worst_day_idx]

print("Best Revenue Day :", best_day["date"].date(), f"→ ₹{best_day['revenue']:.2f}")
print("Worst Revenue Day:", worst_day["date"].date(), f"→ ₹{worst_day['revenue']:.2f}")
print()

# 5) PRODUCT-LEVEL ANALYSIS

product_revenue = df.groupby("product")["revenue"].sum().reset_index()

print("===== REVENUE BY PRODUCT =====")
for _, row in product_revenue.iterrows():
    print(f"{row['product']} → ₹{row['revenue']:.2f}")
print()

# Best-selling product by revenue
best_product_idx = np.argmax(product_revenue["revenue"].values)
best_product = product_revenue.iloc[best_product_idx]

print("Top Product by Revenue:", best_product["product"], f"→ ₹{best_product['revenue']:.2f}")
print()

# 6) MONTHLY ANALYSIS (EVEN IF SAMPLE DATA IS SMALL)

df["month"] = df["date"].dt.to_period("M")

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

print("===== MONTHLY REVENUE =====")
for _, row in monthly_revenue.iterrows():
    print(f"{row['month']} → ₹{row['revenue']:.2f}")
print()

# 7) MOVING AVERAGE OF DAILY REVENUE (TREND)

# Sort by date (just to be safe)
daily_revenue = daily_revenue.sort_values("date").reset_index(drop=True)

# Use a 3-day moving average
daily_revenue["revenue_ma_3"] = daily_revenue["revenue"].rolling(window=3).mean()

print("===== DAILY REVENUE WITH 3-DAY MOVING AVERAGE =====")
for _, row in daily_revenue.iterrows():
    date_str = row["date"].date()
    rev = row["revenue"]
    ma = row["revenue_ma_3"]
    print(f"{date_str} → Revenue: ₹{rev:.2f}", end="")
    if not np.isnan(ma):
        print(f" | 3-day MA: ₹{ma:.2f}")
    else:
        print(" | 3-day MA: N/A (not enough data yet)")
print()

# 8) EXPORT REPORTS

daily_revenue.to_csv("daily_revenue_report.csv", index=False)
product_revenue.to_csv("product_revenue_report.csv", index=False)
monthly_revenue.to_csv("monthly_revenue_report.csv", index=False)

print("Reports exported: daily_revenue_report.csv, product_revenue_report.csv, monthly_revenue_report.csv")
