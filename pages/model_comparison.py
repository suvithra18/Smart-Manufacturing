import streamlit as st
import pandas as pd
import plotly.express as px

st.header(
    "🏆 Model Comparison"
)

df = pd.DataFrame({

    "Model": [
        "Random Forest",
        "Decision Tree",
        "KNN",
        "SVM",
        "Neural Network"
    ],

    "Accuracy": [
        95,
        88,
        90,
        92,
        96
    ]
})

st.dataframe(
    df,
    use_container_width=True
)

st.subheader(
    "📊 Accuracy Comparison"
)

fig = px.bar(
    df,
    x="Model",
    y="Accuracy",
    text="Accuracy",
    title="Model Performance Comparison"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

best_model = df.loc[
    df["Accuracy"].idxmax()
]

st.success(
    f"🥇 Best Model: {best_model['Model']} "
    f"({best_model['Accuracy']}%)"
)