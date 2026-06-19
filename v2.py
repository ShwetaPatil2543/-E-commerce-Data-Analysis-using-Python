import streamlit as st
import pandas as pd
import plotly.express as px
import io
import plotly.io as pio


# Load Data
df = pd.read_csv("Sample - Superstore.csv", encoding='latin1')
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Sidebar Filters
st.sidebar.header("Filter Data")

# Year Filter
years = df['Order Date'].dt.year.sort_values().unique().tolist()
years.insert(0, 'All')
selected_year = st.sidebar.selectbox("Select Year", years)

# Region Filter
regions = df['Region'].unique().tolist()
regions.insert(0, 'All')
selected_region = st.sidebar.selectbox("Select Region", regions)

# Category Filter
categories = df['Category'].unique().tolist()
categories.insert(0, 'All')
selected_category = st.sidebar.selectbox("Select Category", categories)

# Apply Filters
filtered_df = df.copy()
if selected_year != 'All':
    filtered_df = filtered_df[filtered_df['Order Date'].dt.year == selected_year]
if selected_region != 'All':
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]
if selected_category != 'All':
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]

# Metrics
st.title("E-Commerce Sales Dashboard")
total_revenue = filtered_df['Sales'].sum()
total_orders = filtered_df['Order ID'].nunique()
avg_order_value = total_revenue / total_orders if total_orders else 0

st.metric("Total Revenue", f"${total_revenue:,.2f}")
st.metric("Total Orders", total_orders)
st.metric("Average Order Value", f"${avg_order_value:,.2f}")

# Sales Over Time
st.subheader("Sales Over Time")
sales_trend = filtered_df.groupby('Order Date')['Sales'].sum().reset_index()
fig1 = px.line(sales_trend, x='Order Date', y='Sales', title='Sales Trend')
st.plotly_chart(fig1)
#st.download_button("Download Sales Trend Chart", fig1.to_image(format="png"), "sales_trend.png")

# Top 5 Products
st.subheader("Top 5 Products by Sales")
top_products = filtered_df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(5).reset_index()
fig2 = px.bar(top_products, x='Product Name', y='Sales', title='Top 5 Products')
st.plotly_chart(fig2)
#st.download_button("Download Top Products Chart", fig2.to_image(format="png"), "top_products.png")

# Orders by Category
st.subheader("Orders by Category")
category_orders = filtered_df['Category'].value_counts().reset_index()
category_orders.columns = ['Category', 'count']
fig3 = px.pie(category_orders, names='Category', values='count', title='Orders by Category')
st.plotly_chart(fig3)
#st.download_button("Download Category Orders Chart", fig3.to_image(format="png"), "category_orders.png")

# Profit Heatmap
st.subheader("Profit Heatmap")
heatmap_data = filtered_df.pivot_table(index='Sub-Category', columns='Region', values='Profit', aggfunc='sum', fill_value=0)
fig4 = px.imshow(heatmap_data, text_auto=True, aspect="auto", title='Profit Heatmap')
st.plotly_chart(fig4)
#st.download_button("Download Profit Heatmap", fig4.to_image(format="png"), "profit_heatmap.png")
