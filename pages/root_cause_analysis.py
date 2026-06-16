import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv(
    "data/Smart_Manufacturing_Analytics.csv"
)

st.title("🔍 Root Cause Analysis")

st.markdown(
    """
    Identify key factors contributing
    to machine failures and quality issues.
    """
)

features = [
    "Temperature",
    "Pressure",
    "MachineSpeed",
    "Humidity",
    "Vibration",
    "PowerConsumption",
    "ToolWear",
    "OperatorExperience",
    "ProductionTime",
    "MaintenanceCost"
]

# Verify required columns exist
required_cols = features + [
    "FailureStatus",
    "QualityScore"
]

missing_cols = [
    col for col in required_cols
    if col not in df.columns
]

if missing_cols:

    st.error(
        f"Missing columns in dataset: {missing_cols}"
    )

else:

    X = df[features]

    y = df["FailureStatus"]

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    importance_df = pd.DataFrame(
        {
            "Feature": features,
            "Importance": model.feature_importances_
        }
    )

    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    st.subheader(
        "📊 Failure Driver Importance"
    )

    fig = px.bar(
        importance_df,
        x="Importance",
        y="Feature",
        orientation="h",
        title="Feature Importance for Failure Prediction"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader(
        "🏆 Top Root Causes"
    )

    st.dataframe(
        importance_df.head(10),
        use_container_width=True
    )

    st.subheader(
        "📈 Correlation with Quality Score"
    )

    correlation = (
        df[
            features +
            ["QualityScore"]
        ]
        .corr(numeric_only=True)["QualityScore"]
        .sort_values(
            ascending=False
        )
    )

    st.dataframe(
        correlation
        .reset_index()
        .rename(
            columns={
                "index": "Feature",
                "QualityScore": "Correlation"
            }
        ),
        use_container_width=True
    )

    st.success(
        f"🎯 Most Influential Factor: "
        f"{importance_df.iloc[0]['Feature']}"
    )