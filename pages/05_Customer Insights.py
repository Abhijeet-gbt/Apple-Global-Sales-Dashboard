import pandas as pd 
import seaborn as sns 
import matplotlib.pyplot as plt
import streamlit as st
from utils.data_loader import load_data
import plotly.express as px 
import time

df = load_data()
country = st.selectbox("Select Country",sorted(df["country"].unique()))

product_sale_by_country = df[df["country"] == country].groupby(["category","country"])["units_sold"].sum().sort_values(ascending=False).reset_index()

relation_dis_units_sold = (
    df[df["country"] == country]
    .groupby("category")
    .agg(
        units_sold=("units_sold", "sum"),      # total units sold
        discount_pct=("discount_pct", "mean")  # avg discount %
    )
    .reset_index()
)

if st.button("Show Data of it"):
    with st.spinner("Wait 😊💌"):
        time.sleep(3)
        st.write(relation_dis_units_sold)


fig = px.bar(
    product_sale_by_country,
    x="category",
    y="units_sold",
    color="category",
    text_auto=True,
    title=f"Units Sold in {country}"
)

fig.update_layout(
    template="plotly_white",
    showlegend=False
)

plt.tight_layout()
st.plotly_chart(fig, use_container_width=True)

fig = px.scatter(
    relation_dis_units_sold,
    x="units_sold",
    y="discount_pct",
    color="category",
    size="units_sold",
    hover_name="category",
    title="Discount vs Units Sold"
)

fig.update_layout(
    template="plotly_white"
)
plt.tight_layout()
st.plotly_chart(fig, use_container_width=True)





