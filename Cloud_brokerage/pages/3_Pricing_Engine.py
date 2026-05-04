import streamlit as st

st.title("💰 Dynamic Pricing Engine")

demand = st.slider("Predicted Demand", 0.0, 10.0, 5.0)

base_price = 10
k = 1.5

price = base_price + k * demand

st.metric("💲 Price", f"₹{price:.2f}")

if demand > 7:
    st.warning("High Demand → Increased Price")
elif demand < 4:
    st.info("Low Demand → Discount Applied")