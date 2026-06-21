import streamlit as st
import pickle
import numpy as np


# Load model
import pickle

import os
import pickle

current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, "house_model.pkl")

print("Looking for model at:", model_path)
print("Exists:", os.path.exists(model_path))

model = pickle.load(open(model_path, "rb"))

st.set_page_config(page_title="House Price Prediction")

st.title("🏠 House Price Prediction")

st.write("Enter the house details below:")

# Inputs
area = st.number_input("Area (sq.ft)", min_value=500)
bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10)
bathrooms = st.number_input("Bathrooms", min_value=1, max_value=10)
stories = st.number_input("Stories", min_value=1, max_value=5)

mainroad = st.selectbox("Main Road", ["yes", "no"])
guestroom = st.selectbox("Guest Room", ["yes", "no"])
basement = st.selectbox("Basement", ["yes", "no"])
hotwaterheating = st.selectbox("Hot Water Heating", ["yes", "no"])
airconditioning = st.selectbox("Air Conditioning", ["yes", "no"])

parking = st.number_input("Parking Spaces", min_value=0, max_value=5)

prefarea = st.selectbox("Preferred Area", ["yes", "no"])

furnishingstatus = st.selectbox(
    "Furnishing Status",
    ["furnished", "semi-furnished", "unfurnished"]
)

# Convert categorical values
mainroad = 1 if mainroad == "yes" else 0
guestroom = 1 if guestroom == "yes" else 0
basement = 1 if basement == "yes" else 0
hotwaterheating = 1 if hotwaterheating == "yes" else 0
airconditioning = 1 if airconditioning == "yes" else 0
prefarea = 1 if prefarea == "yes" else 0

# Encoding furnishing status
# One-hot encoding furnishing status
semi_furnished = 0
unfurnished = 0

if furnishingstatus == "semi-furnished":
    semi_furnished = 1
elif furnishingstatus == "unfurnished":
    unfurnished = 1

# Predict button
if st.button("Predict Price"):

    features = np.array([[
    area,
    bedrooms,
    bathrooms,
    stories,
    parking,
    mainroad,
    guestroom,
    basement,
    hotwaterheating,
    airconditioning,
    prefarea,
    semi_furnished,
    unfurnished
]])

    prediction = model.predict(features)

    st.success(f"Predicted House Price: ₹ {prediction[0]:,.2f}")