import pandas as pd 
import streamlit as st
import matplotlib.pyplot as plt 
import seaborn as sns
import time
import plotly.express as px
from utils.data_loader import load_data

st.title("Product Sales Dashboard")
df = load_data()

region = st.selectbox("Select Region",sorted(df["region"].unique()))

filitered_df = df[df["region"] == region].groupby(["year","category"])["units_sold"].sum().sort_values(ascending = True).reset_index()

st.write("In almost every Year and Region ther Iphone is dominated by Units Sold but Mac also show a significant Growth ")
fig = px.bar(
    filitered_df,
    x="category",
    y="units_sold",
    color="year",
    barmode="group",
    text_auto=True,
    title=f"Product Sales in {region}"
)

fig.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Category",
    yaxis_title="Units Sold"
)

st.plotly_chart(fig, use_container_width=True)

if st.button("Show Data"):
    with st.spinner("Wait ⚒️😊"):
        time.sleep(3)
        st.write(filitered_df)