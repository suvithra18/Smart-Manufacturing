import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from db_connection import insert_prediction

df = pd.read_csv(
    "data/Smart_Manufacturing_Analytics.csv"
)

st.title("🔧 Predictive Maintenance System")

st.markdown(
    """
    Predict machine failure risk based on
    operational parameters and maintenance indicators.
    """
)

features = [
    "Temperature",
    "Pressure",
    "Vibration",
    "ToolWear",
    "DowntimeMinutes"
]

X = df[features]
y = df["FailureStatus"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

st.success(
    f"Model Accuracy : {accuracy * 100:.2f}%"
)

# Feature Importance

st.subheader(
    "📊 Feature Importance"
)

importance_df = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
}).sort_values(
    by="Importance",
    ascending=False
)

fig = px.bar(
    importance_df,
    x="Feature",
    y="Importance",
    title="Failure Drivers"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# Input Section

st.subheader(
    "⚙ Predict Maintenance Risk"
)

col1, col2 = st.columns(2)

with col1:

    temp = st.number_input(
        "Temperature",
        min_value=0.0,
        value=75.0
    )

    pressure = st.number_input(
        "Pressure",
        min_value=0.0,
        value=40.0
    )

    vibration = st.number_input(
        "Vibration",
        min_value=0.0,
        value=5.0
    )

with col2:

    toolwear = st.number_input(
        "Tool Wear",
        min_value=0.0,
        value=50.0
    )

    downtime = st.number_input(
        "Downtime Minutes",
        min_value=0.0,
        value=30.0
    )

if st.button(
    "Predict Failure Risk"
):

    input_data = pd.DataFrame(
        [[
            temp,
            pressure,
            vibration,
            toolwear,
            downtime
        ]],
        columns=features
    )

    prediction = model.predict(
        input_data
    )[0]

    probability = (
        model.predict_proba(
            input_data
        )[0][1] * 100
    )

    st.metric(
        "Failure Probability",
        f"{probability:.2f}%"
    )

    if prediction == 1:

        result_text = "High Failure Risk"

        st.error(
            "⚠ High Failure Risk Detected"
        )

    else:

        result_text = "Normal Operation"

        st.success(
            "✅ Machine Operating Normally"
        )

    insert_prediction(
        "Predictive Maintenance",
        result_text
    )

    st.subheader(
        "🛠 Maintenance Recommendations"
    )

    recommendations = []

    if temp > 90:
        recommendations.append(
            "Reduce machine temperature."
        )

    if vibration > 8:
        recommendations.append(
            "Inspect bearings and rotating parts."
        )

    if toolwear > 80:
        recommendations.append(
            "Replace worn-out tools."
        )

    if downtime > 60:
        recommendations.append(
            "Investigate frequent downtime causes."
        )

    if pressure > 70:
        recommendations.append(
            "Check pressure control system."
        )

    if recommendations:

        for rec in recommendations:
            st.warning(rec)

    else:

        st.info(
            "No critical maintenance actions required."
        )

st.divider()

st.subheader(
    "📈 Failure Status Distribution"
)

failure_counts = (
    df["FailureStatus"]
    .value_counts()
    .reset_index()
)

failure_counts.columns = [
    "Status",
    "Count"
]

fig2 = px.pie(
    failure_counts,
    names="Status",
    values="Count",
    title="Machine Failure Distribution"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)