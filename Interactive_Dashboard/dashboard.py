import streamlit as st
import pandas as pd
import plotly.express as px

# Page Title
st.title("Sales Performance Dashboard")

# Load Data
df = pd.read_csv("sales_data.csv")

# Show Dataset
st.subheader("Dataset")
st.dataframe(df)

# KPI Metrics
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{df['Sales'].sum():,}")
col2.metric("Total Profit", f"₹{df['Profit'].sum():,}")
col3.metric("Total Customers", df['Customers'].sum())

# Sales Trend
st.subheader("Sales Trend")

fig1 = px.line(
    df,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig1)

# Profit Trend
st.subheader("Profit Trend")

fig2 = px.bar(
    df,
    x="Month",
    y="Profit",
    title="Monthly Profit"
)

st.plotly_chart(fig2)

# Customers Distribution
st.subheader("Customer Distribution")

fig3 = px.pie(
    df,
    values="Customers",
    names="Month",
    title="Customer Share"
)

st.plotly_chart(fig3)