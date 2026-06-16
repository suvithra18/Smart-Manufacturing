import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv(
    "data/Smart_Manufacturing_Analytics.csv"
)

st.title("⚡ Energy Consumption Analytics")

st.markdown(
    """
    Analyze power usage, efficiency,
    energy costs, and optimization opportunities.
    """
)

st.divider()

# KPI Metrics

total_power = round(
    df["PowerConsumption"].sum(),
    2
)

avg_power = round(
    df["PowerConsumption"].mean(),
    2
)

total_production = (
    df["ProductionQuantity"].sum()
)

energy_efficiency = round(
    total_production / total_power,
    2
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Power Consumption",
    f"{total_power:.2f} kWh"
)

col2.metric(
    "Average Power",
    f"{avg_power:.2f} kWh"
)

col3.metric(
    "Production Quantity",
    int(total_production)
)

col4.metric(
    "Energy Efficiency",
    energy_efficiency
)

st.divider()

# Power Trend

st.subheader(
    "📈 Power Consumption Trend"
)

trend_df = (
    df.groupby("ProductionDate")["PowerConsumption"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    trend_df,
    x="ProductionDate",
    y="PowerConsumption",
    markers=True,
    title="Daily Power Consumption"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.divider()

# Shift Wise Energy

st.subheader(
    "🏭 Shift-wise Energy Usage"
)

shift_df = (
    df.groupby("Shift")["PowerConsumption"]
    .mean()
    .reset_index()
)

fig2 = px.bar(
    shift_df,
    x="Shift",
    y="PowerConsumption",
    title="Average Power Consumption by Shift"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.divider()

# Production vs Power

st.subheader(
    "⚙ Production vs Energy Usage"
)

fig3 = px.scatter(
    df,
    x="ProductionQuantity",
    y="PowerConsumption",
    color="Shift",
    title="Production Quantity vs Power Consumption"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.divider()

# Energy Cost Calculator

st.subheader(
    "💰 Energy Cost Estimation"
)

unit_cost = st.number_input(
    "Electricity Cost per kWh",
    min_value=1.0,
    value=8.0
)

estimated_cost = round(
    total_power * unit_cost,
    2
)

st.metric(
    "Estimated Energy Cost",
    f"₹ {estimated_cost:,.2f}"
)

st.divider()

# Efficiency Status

st.subheader(
    "📊 Energy Efficiency Status"
)

if energy_efficiency >= 3:

    st.success(
        "Excellent Energy Efficiency"
    )

elif energy_efficiency >= 2:

    st.info(
        "Good Energy Efficiency"
    )

else:

    st.warning(
        "Energy Efficiency Needs Improvement"
    )

st.divider()

# Recommendations

st.subheader(
    "🤖 Energy Optimization Suggestions"
)

recommendations = []

if avg_power > 300:
    recommendations.append(
        "High average power consumption detected."
    )

if energy_efficiency < 2:
    recommendations.append(
        "Improve production output per energy unit."
    )

if estimated_cost > 50000:
    recommendations.append(
        "Energy expenses are significantly high."
    )

if recommendations:

    for item in recommendations:
        st.warning(item)

else:

    st.success(
        "Energy utilization is optimized."
    )

st.divider()

# Data Preview

st.subheader(
    "📋 Energy Dataset Preview"
)

st.dataframe(
    df[
        [
            "ProductionDate",
            "Shift",
            "PowerConsumption",
            "ProductionQuantity"
        ]
    ].head(20),
    use_container_width=True
)