import streamlit as st
import pandas as pd

 

df = pd.read_csv("features.csv")

st.title("Threat Intelligence Dashboard")

st.write("Total logs:", len(df))

st.line_chart(df["total_bytes"])

st.write("Sample data:")

st.dataframe(df.head())