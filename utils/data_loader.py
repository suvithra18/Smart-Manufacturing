import pandas as pd
import streamlit as st


@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/Smart_Manufacturing_Analytics_800Rows.csv"
    )

    if "ProductionDate" in df.columns:

        df["ProductionDate"] = pd.to_datetime(
            df["ProductionDate"]
        )

    return df