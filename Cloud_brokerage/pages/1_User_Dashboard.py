import streamlit as st

st.title("👤 User Dashboard")

st.subheader("Request Cloud Service")

username = st.text_input("Username")
service = st.selectbox("Select Service", ["Compute", "Storage", "VM"])
region = st.selectbox("Region", ["US-East", "Asia", "Europe"])

if st.button("Submit Request"):
    st.success(f"Request submitted for {service} in {region}")