import streamlit as st
import joblib

st.header(
    "🤖 Machine Clustering"
)

try:

    kmeans_model = joblib.load(
        "models/kmeans_model.pkl"
    )

    temp = st.number_input(
        "Temperature",
        value=70.0
    )

    pressure = st.number_input(
        "Pressure",
        value=50.0
    )

    speed = st.number_input(
        "Machine Speed",
        value=2500.0
    )

    if st.button(
        "Find Cluster"
    ):

        cluster = kmeans_model.predict(
            [[
                temp,
                pressure,
                speed
            ]]
        )

        st.success(
            f"Machine belongs to Cluster {cluster[0]}"
        )

except Exception as e:

    st.error(
        f"Model Loading Error: {e}"
    )