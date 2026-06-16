import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv(
    "data/Smart_Manufacturing_Analytics.csv"
)

st.title("🕒 Shift Performance Analysis")

st.markdown(
    """
    Analyze manufacturing performance
    across Morning, Evening, and Night shifts.
    """
)

required_columns = [
    "Shift",
    "ProductionQuantity",
    "QualityScore",
    "PowerConsumption",
    "FailureStatus"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:

    st.error(
        f"Missing columns: {missing_columns}"
    )

else:

    st.divider()

    # Shift Summary

    shift_summary = (
        df.groupby("Shift")
        .agg(
            {
                "ProductionQuantity": "sum",
                "QualityScore": "mean",
                "PowerConsumption": "mean",
                "FailureStatus": "sum"
            }
        )
        .reset_index()
    )

    shift_summary["QualityScore"] = (
        shift_summary["QualityScore"]
        .round(2)
    )

    shift_summary["PowerConsumption"] = (
        shift_summary["PowerConsumption"]
        .round(2)
    )

    st.subheader(
        "📊 Shift Performance Summary"
    )

    st.dataframe(
        shift_summary,
        use_container_width=True
    )

    st.divider()

    # Production Analysis

    st.subheader(
        "🏭 Production Quantity by Shift"
    )

    fig1 = px.bar(
        shift_summary,
        x="Shift",
        y="ProductionQuantity",
        color="Shift",
        text_auto=True
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    st.divider()

    # Quality Analysis

    st.subheader(
        "⭐ Average Quality Score"
    )

    fig2 = px.bar(
        shift_summary,
        x="Shift",
        y="QualityScore",
        color="Shift",
        text_auto=True
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.divider()

    # Energy Analysis

    st.subheader(
        "⚡ Average Power Consumption"
    )

    fig3 = px.bar(
        shift_summary,
        x="Shift",
        y="PowerConsumption",
        color="Shift",
        text_auto=True
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.divider()

    # Failure Analysis

    st.subheader(
        "⚠ Failure Count by Shift"
    )

    fig4 = px.pie(
        shift_summary,
        names="Shift",
        values="FailureStatus",
        hole=0.4
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    st.divider()

    # Production vs Quality

    st.subheader(
        "📈 Production vs Quality"
    )

    fig5 = px.scatter(
        shift_summary,
        x="ProductionQuantity",
        y="QualityScore",
        size="FailureStatus",
        color="Shift",
        hover_name="Shift"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

    st.divider()

    # KPIs

    best_shift = (
        shift_summary.loc[
            shift_summary["QualityScore"].idxmax()
        ]["Shift"]
    )

    highest_production = (
        shift_summary.loc[
            shift_summary["ProductionQuantity"].idxmax()
        ]["Shift"]
    )

    lowest_failure = (
        shift_summary.loc[
            shift_summary["FailureStatus"].idxmin()
        ]["Shift"]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Best Quality Shift",
        best_shift
    )

    col2.metric(
        "Highest Production",
        highest_production
    )

    col3.metric(
        "Lowest Failure Shift",
        lowest_failure
    )

    st.divider()

    # Recommendations

    st.subheader(
        "🤖 Shift Optimization Recommendations"
    )

    worst_quality = (
        shift_summary.loc[
            shift_summary["QualityScore"].idxmin()
        ]["Shift"]
    )

    highest_failure_shift = (
        shift_summary.loc[
            shift_summary["FailureStatus"].idxmax()
        ]["Shift"]
    )

    highest_energy_shift = (
        shift_summary.loc[
            shift_summary["PowerConsumption"].idxmax()
        ]["Shift"]
    )

    st.warning(
        f"Improve quality monitoring in {worst_quality} shift."
    )

    st.warning(
        f"Investigate failures occurring during {highest_failure_shift} shift."
    )

    st.warning(
        f"Optimize power consumption in {highest_energy_shift} shift."
    )

    st.divider()

    # Raw Data

    st.subheader(
        "📋 Shift Data Preview"
    )

    st.dataframe(
        df[
            [
                "Shift",
                "ProductionQuantity",
                "QualityScore",
                "PowerConsumption",
                "FailureStatus"
            ]
        ].head(20),
        use_container_width=True
    )