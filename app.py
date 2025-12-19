# ===============================
# Crop Yield Prediction App
# ===============================

import streamlit as st
import numpy as np
import joblib

# ---- App Title ----
st.set_page_config(page_title="Crop Yield Predictor", layout="centered")
st.title("🌾 Crop Yield Prediction App")
st.write("Predict crop yield based on temperature input")

# ---- Load Model ----
@st.cache_resource
def load_model():
    return joblib.load("25RP19523.pkl")

model = load_model()

# ---- User Input ----
temperature = st.number_input(
    "Enter Temperature (°C):",
    min_value=-10.0,
    max_value=60.0,
    value=25.0,
    step=0.1
)

# ---- Prediction ----
if st.button("Predict Crop Yield"):
    temp_array = np.array([[temperature]])
    prediction = model.predict(temp_array)

    st.success(f"✅ Predicted Crop Yield: **{prediction[0]:.2f}**")
