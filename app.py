import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("model_pickle", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Medical Insurance Charge Prediction")

st.title("🏥 Medical Insurance Charge Prediction")

st.write("Enter the patient details below.")

# User Inputs
age = st.number_input("Age", min_value=18, max_value=100, value=30)

bmi = st.number_input(
    "BMI",
    min_value=10.0,
    max_value=60.0,
    value=25.0,
    format="%.2f"
)

children = st.number_input(
    "Number of Children",
    min_value=0,
    max_value=10,
    value=0
)

smoker = st.selectbox(
    "Smoker",
    ["No", "Yes"]
)

region = st.selectbox(
    "Region",
    ["Northeast", "Northwest", "Southeast", "Southwest"]
)

# Encoding

# Smoker Encoding
if smoker == "Yes":
    smoker = 1
else:
    smoker = 0

# Region Encoding
region_mapping = {
    "Northeast": 0,
    "Northwest": 1,
    "Southeast": 2,
    "Southwest": 3
}

region = region_mapping[region]

# Prediction
if st.button("Predict Insurance Charge"):

    features = np.array([[age, bmi, children, smoker, region]])

    prediction = model.predict(features)

    st.success(f"Predicted Insurance Charge: ₹ {prediction[0]:,.2f}")