import streamlit as st
import joblib
from db_connection import insert_prediction

st.header("🎯 Defect Prediction")

try:

    rf_model = joblib.load(
        "models/rf_model.pkl"
    )

    temp = st.number_input(
        "Temperature",
        50,
        100,
        75
    )

    pressure = st.number_input(
        "Pressure",
        20,
        80,
        40
    )

    speed = st.number_input(
        "Machine Speed",
        1000,
        5000,
        2500
    )

    exp = st.number_input(
        "Operator Experience",
        1,
        15,
        5
    )

    prod_time = st.number_input(
        "Production Time",
        1,
        12,
        5
    )

    if st.button(
        "Predict Defect"
    ):

        result = rf_model.predict(
            [[
                temp,
                pressure,
                speed,
                exp,
                prod_time
            ]]
        )[0]

        if result == 1:

            prediction_text = (
                "Defective Product"
            )

            st.error(
                "⚠ Defective Product"
            )

        else:

            prediction_text = (
                "Good Quality Product"
            )

            st.success(
                "✅ Good Quality Product"
            )

        insert_prediction(
            "Quality Prediction",
            prediction_text
        )

except Exception as e:

    st.error(
        f"Model Error: {e}"
    )