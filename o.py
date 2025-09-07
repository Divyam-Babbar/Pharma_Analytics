# o.py — Day 2: Business Insights (matplotlib only)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- Load & prepare ---
df = pd.read_csv("salesdaily.csv")
df.columns = df.columns.str.lower()

product_cols = ["m01ab","m01ae","n02ba","n02be","n05b","n05c","r03","r06"]

# total sales per row
df["sales"] = df[product_cols].sum(axis=1)

# parse date & derive features
df["datum"] = pd.to_datetime(df["datum"], errors="coerce")
df = df.dropna(subset=["datum"])
df["weekday name"] = df["datum"].dt.day_name()
df["ym"] = df["datum"].dt.to_period("M").astype(str)  # YYYY-MM

# helper
def savefig(name):
    plt.tight_layout()
    plt.savefig(name, bbox_inches="tight")
    plt.show()
    plt.close()

# --- 1) Top-Growth Products (Avg MoM growth) ---
monthly_by_cat = df.groupby("ym")[product_cols].sum().sort_index()
growth = monthly_by_cat.pct_change().mean().sort_values(ascending=False)

plt.figure(figsize=(7,4))
plt.bar(growth.index, growth.values)
plt.title("Top Growth Products (Avg MoM Growth)")
plt.xlabel("Product Category")
plt.ylabel("Avg Growth Rate")
plt.xticks(rotation=30)
savefig("o1_growth_by_product.png")

# --- 2) Revenue Concentration / Pareto ---
total_sales_by_cat = df[product_cols].sum().sort_values(ascending=False)
cum_share = total_sales_by_cat.cumsum() / total_sales_by_cat.sum()
top5_share = (total_sales_by_cat.head(5).sum() / total_sales_by_cat.sum()) * 100

plt.figure(figsize=(7,4))
plt.bar(total_sales_by_cat.index, total_sales_by_cat.values)
plt.title("Total Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
savefig("o2_total_sales_by_category.png")

plt.figure(figsize=(7,4))
plt.plot(range(len(cum_share)), cum_share.values, marker="o")
plt.axhline(0.8, linestyle="--")
plt.title("Pareto Curve (Cumulative Sales Share)")
plt.xlabel("Category (sorted by sales)")
plt.ylabel("Cumulative Share")
plt.xticks(range(len(cum_share)), cum_share.index, rotation=30)
savefig("o2_pareto_curve.png")

# --- 3) Sales Distribution (Boxplot by Category) ---
plt.figure(figsize=(8,5))
plt.boxplot([df[c] for c in product_cols], labels=product_cols, showfliers=False)
plt.title("Sales Distribution per Product Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=30)
savefig("o3_boxplot_sales_distribution.png")

# --- 4) Heatmap: Weekday vs Category Sales ---
weekday_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
heat = df.groupby("weekday name")[product_cols].sum().reindex(weekday_order)

plt.figure(figsize=(8,5))
im = plt.imshow(heat.values, aspect="auto")
plt.title("Sales Heatmap: Weekday vs Category")
plt.xlabel("Category")
plt.ylabel("Weekday")
plt.xticks(ticks=np.arange(len(product_cols)), labels=product_cols, rotation=45, ha="right")
plt.yticks(ticks=np.arange(len(weekday_order)), labels=weekday_order)
plt.colorbar(im, fraction=0.046, pad=0.04)
savefig("o4_heatmap_weekday_vs_category.png")

# --- 5) Console insights ---
print("\n=== Business Insights ===")
print(f"- Top 5 categories share: {top5_share:.1f}%")
print("- Avg MoM growth by category (desc):")
for k, v in growth.items():
    print(f"  {k}: {v:.3f}")

print("\n✅ Day 2 complete: o1..o4 PNGs saved + insights printed.")
