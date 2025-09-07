import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# -------------------------------
# Load dataset
# -------------------------------
df = pd.read_csv("salesdaily.csv")

# Make column names lowercase for consistency
df.columns = df.columns.str.lower()

# Convert date column (assuming it's called 'datum')
if "datum" in df.columns:
    df["datum"] = pd.to_datetime(df["datum"])
else:
    raise KeyError("No 'datum' column found in dataset. Please check your CSV.")

# -------------------------------
# Detect product columns automatically
# -------------------------------
product_cols = df.select_dtypes(include="number").columns.tolist()

# If 'sales' already exists, remove it
if "sales" in product_cols:
    product_cols.remove("sales")

# Create sales column
df["sales"] = df[product_cols].sum(axis=1)

# -------------------------------
# Create figures
# -------------------------------

# 1. Sales over time
fig_sales = px.line(df, x="datum", y="sales", title="Sales Over Time")

# 2. Total sales per product
product_sales = df[product_cols].sum().reset_index()
product_sales.columns = ["product", "total_sales"]

fig_products = px.bar(
    product_sales,
    x="product",
    y="total_sales",
    title="Total Sales per Product",
    text="total_sales"
)
fig_products.update_traces(texttemplate='%{text:.2s}', textposition="outside")

# 3. Pie chart of product contribution
fig_pie = px.pie(
    product_sales,
    names="product",
    values="total_sales",
    title="Product Contribution to Total Sales"
)

# -------------------------------
# Dash App Layout
# -------------------------------
app = Dash(__name__)

app.layout = html.Div(children=[
    html.H1("📊 Sales Dashboard", style={"textAlign": "center"}),

    dcc.Graph(figure=fig_sales),
    dcc.Graph(figure=fig_products),
    dcc.Graph(figure=fig_pie),
])

# -------------------------------
# Run Server
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
