# app.py
import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# =====================
# Load dataset
# =====================
df = pd.read_csv("salesdaily.csv")

# Ensure lowercase columns
df.columns = df.columns.str.lower()

# Product category columns
product_cols = ["m01ab", "m01ae", "n02ba", "n02be", "n05b", "n05c", "r03", "r06"]

# Add total sales column
df["sales"] = df[product_cols].sum(axis=1)

# Convert date column
if "datum" in df.columns:
    df["datum"] = pd.to_datetime(df["datum"])

# =====================
# Initialize Dash app
# =====================
app = dash.Dash(__name__)

# =====================
# Layout
# =====================
app.layout = html.Div([
    html.H1("📊 Sales Dashboard", style={"textAlign": "center"}),

    # Dropdown for interactive category selection
    html.Div([
        html.Label("Select Category:"),
        dcc.Dropdown(
            id="category-dropdown",
            options=[{"label": col.upper(), "value": col} for col in product_cols],
            value="m01ab",
            clearable=False
        )
    ], style={"width": "40%", "margin": "auto"}),

    # Graphs
    dcc.Graph(id="daily-sales-trend"),
    dcc.Graph(id="monthly-sales-bar"),
    dcc.Graph(id="weekday-sales-bar"),
    dcc.Graph(id="avg-sales-category")
])

# =====================
# Callbacks
# =====================
@app.callback(
    Output("daily-sales-trend", "figure"),
    Output("monthly-sales-bar", "figure"),
    Output("weekday-sales-bar", "figure"),
    Output("avg-sales-category", "figure"),
    Input("category-dropdown", "value")
)
def update_graphs(selected_category):
    # --- Daily trend
    daily_sales = df.groupby("datum")[selected_category].sum().reset_index()
    fig_daily = px.line(daily_sales, x="datum", y=selected_category,
                        title=f"Daily Trend of {selected_category.upper()}")

    # --- Monthly sales
    if "month" in df.columns:
        monthly_sales = df.groupby("month")[selected_category].sum().reset_index()
        fig_monthly = px.bar(monthly_sales, x="month", y=selected_category,
                             title=f"Monthly Sales of {selected_category.upper()}",
                             color=selected_category)
    else:
        fig_monthly = px.bar(title="No 'month' column in dataset")

    # --- Weekday sales
    if "weekday name" in df.columns:
        weekday_sales = df.groupby("weekday name")[selected_category].sum().reset_index()
        fig_weekday = px.bar(weekday_sales, x="weekday name", y=selected_category,
                             title=f"Sales by Weekday of {selected_category.upper()}",
                             color=selected_category)
    else:
        fig_weekday = px.bar(title="No 'weekday name' column in dataset")

    # --- Average sales by category
    avg_sales = df[product_cols].mean().reset_index()
    avg_sales.columns = ["Category", "Avg Sales"]
    fig_avg = px.bar(avg_sales, x="Category", y="Avg Sales",
                     title="Average Sales by Category",
                     color="Avg Sales")

    return fig_daily, fig_monthly, fig_weekday, fig_avg

# =====================
# Run app
# =====================
if __name__ == "__main__":
    app.run(debug=True)
