import streamlit as st

st.title("🔐 Zero Trust Security")

identity = st.slider("Identity Score", 0.0, 1.0, 0.8)
device = st.slider("Device Trust", 0.0, 1.0, 0.7)
behavior = st.slider("Behavior Score", 0.0, 1.0, 0.75)

trust = (identity + device + behavior) / 3

if st.button("Authenticate"):
    if trust >= 0.7:
        st.success(f"Access Granted ✅ (Trust: {trust:.2f})")
    else:
        st.error(f"Access Denied ❌ (Trust: {trust:.2f})")