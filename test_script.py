import streamlit as st
import pandas as pd
st.write("Hello World")

df=pd.read_csv("cars24-car-price (1).csv")
st.dataframe(df)