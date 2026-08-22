import streamlit as st 
import pandas as pd 
import seaborn as sns 
import matplotlib.pyplot as plt
import time
import plotly.express as px 
from utils.data_loader import load_data

df = load_data()

st.title("Sales Analysis 🔥")

country = st.selectbox("Select Country",sorted(df["country"].unique()))

filtered_df = (
    df[df["country"] == country].groupby("city")["revenue_usd"].sum().sort_values(ascending = False).head(5).reset_index()
)

fig = px.bar(
    filtered_df,
    x="city",
    y="revenue_usd",
    title="Revenue by City",
    text_auto=True,
    color="revenue_usd",
    color_continuous_scale="Blues"
)

fig.update_layout(
    template="plotly_white",
    xaxis_title="City",
    yaxis_title="Revenue (USD)"
)

st.plotly_chart(fig, use_container_width=True)

if st.button("Show Data"):
    with st.spinner("Showing Data"):
        time.sleep(2)
    st.write(filtered_df)