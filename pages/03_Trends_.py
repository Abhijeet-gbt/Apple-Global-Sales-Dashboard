import pandas as pd 
import time
import streamlit as st 
import matplotlib.pyplot as plt
import seaborn as sns 
import plotly.express as px 
from utils.data_loader import load_data

df = load_data()

st.title("Trends Analysis 📈")

month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]



df["sale_date"] = pd.to_datetime(df["sale_date"])

country = st.selectbox("Select Country",sorted(df["country"].unique()))

filitered__df = (df[(df["country"] == country)].groupby(["month","year"])["revenue_usd"].sum().reset_index())

filitered__df["month"] = pd.Categorical(filitered__df["month"],
                                        categories= month_order,
                                        ordered=True)

st.write("In year by year there is significant growth in Revenue in the last Months of the year")

fig = px.line(
    filitered__df,
    x="month",
    y="revenue_usd",
    color="year",
    markers=True,
    color_discrete_sequence=px.colors.qualitative.Bold,
    title=f"Month Wise {country} Sales Trend"
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Revenue"
)

st.plotly_chart(fig, use_container_width=True)

if st.checkbox("Show Data"): 
    st.spinner()
    time.sleep(2)
    st.write(filitered__df)