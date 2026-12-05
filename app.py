

import streamlit as st
import pandas as pd
import joblib

model = joblib.load('electricity_model.pkl')

st.set_page_config(
    page_title="Electricity Bill Prediction",
    page_icon="⚡",
    layout="centered"
)

st.title("Electricity Bill Prediction")

st.write(
    "Estimate your monthly electricity bill "
    "based on household electricity usage."
)

st.divider()

occupants = st.number_input(
    "Number of Occupants",
    min_value=1,
    max_value=20,
    value=3
)

units = st.number_input(
    "Monthly Units Consumed (kWh)",
    min_value=0,
    max_value=2000,
    value=160
)

appliances = st.number_input(
    "Number of Electrical Appliances",
    min_value=0,
    max_value=50,
    value=7
)

if st.button("Predict Electricity Bill"):

    input_data = pd.DataFrame({
        'Occupants': [occupants],
        'Units_Consumed': [units],
        'Appliances': [appliances]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Estimated Monthly Electricity Bill: ₹{prediction[0]:.2f}"
    )

    st.caption(
        "This is an educational prediction using illustrative data."
    )