# j.py
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("salesdaily.csv")

# Product columns
product_cols = ["M01AB", "M01AE", "N02BA", "N02BE", "N05B", "N05C", "R03", "R06"]

# Create sales column
df["sales"] = df[product_cols].sum(axis=1)

# Parse date and create time fields
df["datum"] = pd.to_datetime(df["datum"], dayfirst=False, errors="coerce")
df = df.dropna(subset=["datum"])
df["year"] = df["datum"].dt.year
df["month"] = df["datum"].dt.month
df["weekday name"] = df["datum"].dt.day_name()

# 1. Total Sales per Month
monthly = df.groupby("month")["sales"].sum().reindex(range(1,13), fill_value=0)
plt.figure(figsize=(6,4)); plt.bar(monthly.index, monthly.values)
plt.title("Total Sales per Month"); plt.xlabel("Month"); plt.ylabel("Total Sales")
plt.tight_layout(); plt.savefig("analysis1_total_sales_per_month.png"); plt.show(); plt.close()

# 2. Histogram of Daily Sales
plt.figure(figsize=(6,4)); plt.hist(df["sales"], bins=20)
plt.title("Distribution of Daily Sales"); plt.xlabel("Sales"); plt.ylabel("Frequency")
plt.tight_layout(); plt.savefig("analysis2_hist_daily_sales.png"); plt.show(); plt.close()

# 3. Sales Trend Over Time
daily = df.groupby("datum")["sales"].sum().sort_index()
plt.figure(figsize=(10,5)); plt.plot(daily.index, daily.values)
plt.title("Daily Sales Trend"); plt.xlabel("Date"); plt.ylabel("Sales")
plt.tight_layout(); plt.savefig("analysis3_daily_sales_trend.png"); plt.show(); plt.close()

# 4. Max/Min Sales Day (printed)
max_day = df.loc[df["sales"].idxmax()]
min_day = df.loc[df["sales"].idxmin()]
print("\n=== Max and Min Sales Day ==="); print("Max Sales Day:", max_day); print("Min Sales Day:", min_day)

# 5. Total Sales by Weekday
weekday_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
weekday = df.groupby("weekday name")["sales"].sum().reindex(weekday_order)
plt.figure(figsize=(6,4)); plt.bar(weekday.index, weekday.values)
plt.title("Total Sales by Weekday"); plt.xlabel("Weekday"); plt.ylabel("Total Sales"); plt.xticks(rotation=30)
plt.tight_layout(); plt.savefig("analysis5_sales_by_weekday.png"); plt.show(); plt.close()

# 6. Average Sales per Category
avg_by_cat = df[product_cols].mean().sort_values(ascending=False)
plt.figure(figsize=(6,4)); plt.bar(avg_by_cat.index, avg_by_cat.values)
plt.title("Average Sales per Category"); plt.xlabel("Category"); plt.ylabel("Avg Sales"); plt.xticks(rotation=30)
plt.tight_layout(); plt.savefig("analysis6_avg_sales_by_category.png"); plt.show(); plt.close()

# 7. Correlation Heatmap (categories + sales)
import numpy as np
corr_cols = product_cols + ["sales"]; corr = df[corr_cols].corr()
plt.figure(figsize=(6,5)); im = plt.imshow(corr, aspect="auto")
plt.title("Correlation Heatmap – Product Categories & Total Sales")
plt.xticks(np.arange(len(corr_cols)), corr_cols, rotation=45, ha="right")
plt.yticks(np.arange(len(corr_cols)), corr_cols); plt.colorbar(im, fraction=0.046, pad=0.04)
plt.tight_layout(); plt.savefig("analysis7_correlation_heatmap.png"); plt.show(); plt.close()

# 8. Sales by Year & Month (seasonality)
ym = df.groupby(["year","month"])["sales"].sum().unstack().reindex(columns=range(1,13), fill_value=0)
years = ym.index.tolist(); months = ym.columns.tolist()
plt.figure(figsize=(10,5)); im2 = plt.imshow(ym.values, aspect="auto")
plt.title("Sales by Year & Month"); plt.xlabel("Month"); plt.ylabel("Year")
plt.xticks(np.arange(len(months)), months); plt.yticks(np.arange(len(years)), years); plt.colorbar(im2, fraction=0.046, pad=0.04)
plt.tight_layout(); plt.savefig("analysis8_sales_by_year_month.png"); plt.show(); plt.close()

# 9. Pareto (bar + cumulative line)
vals = avg_by_cat.values; cum = np.cumsum(vals) / np.sum(vals) * 100
plt.figure(figsize=(7,4)); plt.bar(avg_by_cat.index, vals)
plt.title("Pareto Check – Avg Sales per Category & Cumulative %")
plt.xlabel("Category"); plt.ylabel("Avg Sales"); plt.xticks(rotation=30)
ax2 = plt.gca().twinx(); ax2.plot(range(len(cum)), cum, marker="o"); ax2.set_ylabel("Cumulative %")
plt.tight_layout(); plt.savefig("analysis9_pareto_avg_sales_per_category.png"); plt.show(); plt.close()

print("\n✅ All graphs saved and displayed.")
