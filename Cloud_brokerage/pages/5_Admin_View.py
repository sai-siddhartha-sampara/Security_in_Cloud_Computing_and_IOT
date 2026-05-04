import streamlit as st
import pandas as pd

st.title("🧑‍💼 Admin Dashboard")

df = pd.read_csv("data/synthetic_workload.csv")

st.subheader("System Usage Data")

st.line_chart(df["Demand"])

st.subheader("System Status")
st.success("All services running normally")