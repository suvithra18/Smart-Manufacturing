import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv(
    "data/Smart_Manufacturing_Analytics.csv"
)

st.header("📊 Manufacturing Dashboard")

col1, col2, col3, col4 = st.columns(4)

total_products = len(df)

avg_quality = round(
    df["QualityScore"].mean(),
    2
)

max_quality = df["QualityScore"].max()

min_quality = df["QualityScore"].min()

col1.metric(
    "Total Products",
    total_products
)

col2.metric(
    "Average Quality",
    avg_quality
)

col3.metric(
    "Highest Score",
    max_quality
)

col4.metric(
    "Lowest Score",
    min_quality
)

st.subheader(
    "Quality Score Distribution"
)

fig = px.histogram(
    df,
    x="QualityScore",
    nbins=20
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader(
    "Temperature vs Quality"
)

fig2 = px.scatter(
    df,
    x="Temperature",
    y="QualityScore"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)