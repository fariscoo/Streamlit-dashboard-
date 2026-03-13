import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================
# Page config
# =====================
st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales Dashboard")

# =====================
# Load data
# =====================
df = pd.read_csv("orders_full_dashboard.csv")

# Convert date
df['order_date'] = pd.to_datetime(df['order_date'])

# Create year_month
df['year_month'] = df['year'].astype(str) + "-" + df['month'].astype(str)

# =====================
# Sidebar filters
# =====================
st.sidebar.header("Filters")

region_filter = st.sidebar.multiselect(
    "Select Region",
    options=df['region_name'].dropna().unique()
)

year_filter = st.sidebar.multiselect(
    "Select Year",
    options=df['year'].unique()
)

ship_filter = st.sidebar.multiselect(
    "Ship Mode",
    options=df['ship_mode'].unique()
)

# Apply filters
df_filtered = df.copy()

if region_filter:
    df_filtered = df_filtered[df_filtered['region_name'].isin(region_filter)]

if year_filter:
    df_filtered = df_filtered[df_filtered['year'].isin(year_filter)]

if ship_filter:
    df_filtered = df_filtered[df_filtered['ship_mode'].isin(ship_filter)]

# =====================
# KPIs
# =====================
total_sales = df_filtered['sales'].sum()
total_orders = df_filtered['order_id'].nunique()
avg_profit_ratio = df_filtered['profit_ratio'].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Average Profit Ratio", f"{avg_profit_ratio:.2f}")

st.divider()

# =====================
# Sales by Region
# =====================
st.subheader("Sales by Region")

sales_region = df_filtered.groupby('region_name')['sales'].sum().reset_index()

fig1, ax1 = plt.subplots()

sns.barplot(data=sales_region, x='region_name', y='sales', ax=ax1)

st.pyplot(fig1)

# =====================
# Sales Trend
# =====================
st.subheader("Sales Trend by Month")

sales_month = df_filtered.groupby('year_month')['sales'].sum().reset_index()

fig2, ax2 = plt.subplots(figsize=(10,5))

sns.lineplot(data=sales_month, x='year_month', y='sales', marker='o', ax=ax2)

plt.xticks(rotation=45)

st.pyplot(fig2)

# =====================
# Top Products
# =====================
st.subheader("Top 10 Products")

top_products = df_filtered.groupby('product_name')['sales'].sum().reset_index()

top_products = top_products.sort_values('sales', ascending=False).head(10)

fig3, ax3 = plt.subplots(figsize=(10,5))

sns.barplot(data=top_products, x='product_name', y='sales', ax=ax3)

plt.xticks(rotation=45)

st.pyplot(fig3)

# =====================
# Sales Distribution by Region
# =====================
st.subheader("Sales Distribution by Region")

fig4, ax4 = plt.subplots()

ax4.pie(
    sales_region['sales'],
    labels=sales_region['region_name'],
    autopct='%1.1f%%',
    startangle=90
)

st.pyplot(fig4)