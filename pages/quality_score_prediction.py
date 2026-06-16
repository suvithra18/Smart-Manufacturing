import streamlit as st
import joblib

st.header(
    "📈 Quality Score Prediction"
)

try:

    regression_model = joblib.load(
        "models/regression_model.pkl"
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
        "Predict Quality Score"
    ):

        score = regression_model.predict(
            [[
                temp,
                pressure,
                speed,
                exp,
                prod_time
            ]]
        )

        st.metric(
            "Predicted Score",
            round(
                score[0],
                2
            )
        )

        if score[0] >= 90:

            st.success(
                "🌟 Excellent Quality"
            )

        elif score[0] >= 75:

            st.info(
                "✅ Good Quality"
            )

        elif score[0] >= 60:

            st.warning(
                "⚠ Average Quality"
            )

        else:

            st.error(
                "❌ Poor Quality"
            )

except Exception as e:

    st.error(
        f"Model Error: {e}"
    )