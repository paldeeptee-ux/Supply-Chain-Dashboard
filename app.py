import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(page_title="Supply Chain Dashboard",
                   layout="wide")

# Load Data
df = pd.read_csv("Cloud_SupplyChain_Dataset.csv")

# Convert Date
df["timestamp"] = pd.to_datetime(df["timestamp"])

st.title("📦 Cloud Supply Chain Demand Dashboard")

# Sidebar Filters
category = st.sidebar.multiselect(
    "Product Category",
    df["product_category"].unique(),
    default=df["product_category"].unique()
)

warehouse = st.sidebar.multiselect(
    "Warehouse",
    df["warehouse_location"].unique(),
    default=df["warehouse_location"].unique()
)

filtered_df = df[
    (df["product_category"].isin(category)) &
    (df["warehouse_location"].isin(warehouse))
]

# KPIs
total_sales = filtered_df["units_sold"].sum()
total_inventory = filtered_df["inventory_level"].sum()
avg_demand = filtered_df["demand_forecast"].mean()
avg_delay = filtered_df["truck_arrival_delay_mins"].mean()

col1,col2,col3,col4 = st.columns(4)

col1.metric("Total Units Sold", f"{total_sales:,}")
col2.metric("Inventory Level", f"{total_inventory:,}")
col3.metric("Avg Demand Forecast", round(avg_demand,2))
col4.metric("Avg Truck Delay", round(avg_delay,2))

# Sales Trend
sales_trend = filtered_df.groupby("timestamp")["units_sold"].sum().reset_index()

fig1 = px.line(
    sales_trend,
    x="timestamp",
    y="units_sold",
    title="Units Sold Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# Product Category Sales
category_sales = (
    filtered_df.groupby("product_category")["units_sold"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    category_sales,
    x="product_category",
    y="units_sold",
    title="Sales by Product Category"
)

st.plotly_chart(fig2, use_container_width=True)

# Warehouse Inventory
warehouse_inventory = (
    filtered_df.groupby("warehouse_location")["inventory_level"]
    .sum()
    .reset_index()
)

fig3 = px.pie(
    warehouse_inventory,
    names="warehouse_location",
    values="inventory_level",
    title="Inventory Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# Demand Forecast vs Units Sold
fig4 = px.scatter(
    filtered_df,
    x="demand_forecast",
    y="units_sold",
    color="product_category",
    title="Demand Forecast vs Units Sold"
)

st.plotly_chart(fig4, use_container_width=True)

# Delay Analysis
delay_data = (
    filtered_df.groupby("warehouse_location")
    ["truck_arrival_delay_mins"]
    .mean()
    .reset_index()
)

fig5 = px.bar(
    delay_data,
    x="warehouse_location",
    y="truck_arrival_delay_mins",
    title="Average Truck Arrival Delay"
)

st.plotly_chart(fig5, use_container_width=True)

# Data Table
st.subheader("Dataset Preview")
st.dataframe(filtered_df)