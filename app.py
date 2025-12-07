import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Data Analytics Dashboard", layout="wide")

st.title("📊 Data Analytics Dashboard")
st.markdown("Interactive dashboard for visualizing complex datasets with filters and charts.")
st.markdown("**Tech:** Python | Plotly | Streamlit")

df = pd.DataFrame({
    "Date": pd.date_range(start="2024-01-01", periods=8),
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West"],
    "Sales": [20000, 15000, 18000, 22000, 21000, 17000, 19000, 23000],
    "Profit": [4000, 3000, 3500, 5000, 4500, 3200, 3800, 5200]
})

st.sidebar.header("Filters")
region_filter = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

filtered_df = df[df["Region"].isin(region_filter)]

col1, col2 = st.columns(2)
col1.metric("Total Sales", f"₹ {filtered_df['Sales'].sum():,.0f}")
col2.metric("Total Profit", f"₹ {filtered_df['Profit'].sum():,.0f}")

fig1 = px.line(filtered_df, x="Date", y="Sales", color="Region", title="Sales Trend")
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.bar(filtered_df, x="Region", y="Profit", color="Region", title="Profit by Region")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("📋 Dataset Preview")
st.dataframe(filtered_df)
