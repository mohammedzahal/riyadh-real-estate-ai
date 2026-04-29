import streamlit as st
import pandas as pd
import joblib

# Load the saved brain
model = joblib.load('riyadh_model.pkl')
le_dist = joblib.load('le_district.pkl')
le_front = joblib.load('le_front.pkl')

st.title("🇸🇦 Riyadh Real Estate Price Predictor")
st.write("Enter house details to estimate the annual rent.")

# User Inputs
district = st.selectbox("Select District", le_dist.classes_)
size = st.number_input("Size (sqm)", value=300)
bedrooms = st.slider("Bedrooms", 1, 10, 4)
bathrooms = st.slider("Bathrooms", 1, 10, 3)

# Predict Button
if st.button("Predict Price"):
    dist_id = le_dist.transform([district])[0]
    # (Simplified for the demo - we use 0s for features we aren't inputting here)
    input_data = [[size, 0, bedrooms, bathrooms, 2, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, dist_id, 0]]
    
    prediction = model.predict(input_data)
    st.success(f"Estimated Annual Rent: {prediction[0]:,.2f} SAR")