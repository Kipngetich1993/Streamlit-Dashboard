
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Professional Sales Dashboard", layout="wide")

st.title("📊 Sales Performance Dashboard")

# Sample dataset
data = pd.DataFrame({
    "Month": ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
    "Category A": [120,150,170,160,180,190,210,220,230,240,250,260],
    "Category B": [100,130,140,150,160,170,180,190,200,210,220,230],
    "Category C": [90,110,120,130,140,150,160,170,180,190,200,210]
})

# Sidebar filters
category = st.sidebar.selectbox("Select Category", ["All","Category A","Category B","Category C"])

if category == "All":
    df = data.copy()
    df["Total"] = df[["Category A","Category B","Category C"]].sum(axis=1)
else:
    df = data[["Month", category]].rename(columns={category:"Sales"})

# KPIs
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", int(df.select_dtypes(include='number').sum().sum()))
col2.metric("Average Sales", int(df.select_dtypes(include='number').mean().mean()))
col3.metric("Max Sales", int(df.select_dtypes(include='number').max().max()))

# Charts
st.subheader("Sales Trend")

if category == "All":
    fig = px.line(data, x="Month", y=["Category A","Category B","Category C"], markers=True)
else:
    fig = px.bar(df, x="Month", y="Sales")

st.plotly_chart(fig, use_container_width=True)

st.subheader("Data Table")
st.dataframe(df)
