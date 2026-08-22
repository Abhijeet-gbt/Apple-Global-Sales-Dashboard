import plotly.express as px
from utils.data_loader import load_data
import pandas as pd 
from utils.data_loader import load_data
import streamlit as st
import plotly.express as px  
import time 

st.title("Correlation Matrix ")

df = load_data()

numerical_only = df.select_dtypes(include=["number"])
numerical_only = numerical_only.corr().abs()

fig = px.imshow(numerical_only,
          text_auto=".2f",
          aspect= "auto",
          color_continuous_scale= "RdBu_r",
          zmin=-1,
          zmax=1,
          title = "Correlation Matrix Rating",
          width= 900,
          height = 450
          )

st.plotly_chart(fig, use_container_width=True)

st.write("The correlation matrix shows that revenue_usd and discounted_price_usd have a strong positive correlation of 0.76. This indicates that as the discounted price increases, revenue tends to increase as well.")
st.write("\nThere is also a moderate positive correlation of 0.58 between revenue_local_currency and fx_rate_to_usd.")
st.write("\nUnits_sold and revenue_usd have a correlation of 0.38, indicating a relatively weak-to-moderate positive relationship. Customer_rating has almost no linear correlation with the other numerical variables.")

if st.button("Show Correlation Data"):
    time.sleep(2)
    st.write(numerical_only)


