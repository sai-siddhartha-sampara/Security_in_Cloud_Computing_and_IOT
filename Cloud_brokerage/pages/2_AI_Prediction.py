import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

import streamlit as st
import numpy as np

st.title("🤖 AI Demand Prediction")
# TEMP FAKE MODEL (for UI demo)
def fake_prediction():
    return np.random.uniform(3, 9)

if st.button("Predict Demand"):
    demand = fake_prediction()
    st.success(f"Predicted Demand: {demand:.2f}")


df = pd.read_csv("data/synthetic_workload.csv")

scaler = MinMaxScaler()
scaled = scaler.fit_transform(df)

#model = load_model("lstm_model.h5", compile=False)

# if st.button("Predict Demand"):
#     X_last = scaled[-24:, :-1]
#     X_last = np.expand_dims(X_last, axis=0)

#     prediction = model.predict(X_last)
#     demand = float(prediction[0][0])

#     st.success(f"Predicted Demand: {demand:.2f}")
