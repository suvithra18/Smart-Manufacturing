import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================
# LOAD DATA
# ==================================
df = pd.read_csv("data/Smart_Manufacturing_Analytics.csv")
# ==================================
# PAGE HEADER
# ==================================

st.title("📦 Inventory Optimization Dashboard")

st.markdown("""
Monitor inventory utilization,
stock levels, and reorder planning.
""")

st.divider()

inventory_df = df.copy()

# ==================================
# INVENTORY SETTINGS
# ==================================

st.sidebar.header("⚙ Inventory Settings")

initial_stock = st.sidebar.number_input(
    "Initial Inventory",
    min_value=100,
    value=10000
)

reorder_level = st.sidebar.number_input(
    "Reorder Level",
    min_value=50,
    value=2000
)

lead_time = st.sidebar.number_input(
    "Supplier Lead Time (Days)",
    min_value=1,
    value=7
)

# ==================================
# MATERIAL CONSUMPTION
# ==================================

inventory_df["MaterialConsumed"] = (
    inventory_df["ProductionQuantity"] * 1.2
)

total_consumption = round(
    inventory_df["MaterialConsumed"].sum(),
    2
)

remaining_stock = max(
    initial_stock - total_consumption,
    0
)

avg_daily_consumption = round(
    inventory_df["MaterialConsumed"].mean(),
    2
)

days_remaining = (
    round(
        remaining_stock /
        avg_daily_consumption,
        1
    )
    if avg_daily_consumption > 0
    else 0
)

# ==================================
# KPI CARDS
# ==================================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Current Stock",
    f"{remaining_stock:,.0f}"
)

col2.metric(
    "Total Consumption",
    f"{total_consumption:,.0f}"
)

col3.metric(
    "Avg Daily Usage",
    f"{avg_daily_consumption:.1f}"
)

col4.metric(
    "Days Remaining",
    days_remaining
)

st.divider()

# ==================================
# INVENTORY STATUS
# ==================================

st.subheader("📊 Inventory Status")

if remaining_stock <= reorder_level:

    st.error(
        "🚨 Reorder Required Immediately"
    )

elif remaining_stock <= reorder_level * 1.5:

    st.warning(
        "⚠ Inventory Approaching Reorder Level"
    )

else:

    st.success(
        "✅ Inventory Level Healthy"
    )

st.divider()

# ==================================
# CONSUMPTION BY SHIFT
# ==================================

st.subheader(
    "🏭 Material Consumption by Shift"
)

shift_consumption = (
    inventory_df.groupby("Shift")
    ["MaterialConsumed"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    shift_consumption,
    x="Shift",
    y="MaterialConsumed",
    color="Shift",
    text_auto=True,
    title="Shift-wise Material Consumption"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.divider()

# ==================================
# MATERIAL QUALITY DISTRIBUTION
# ==================================

st.subheader(
    "⭐ Material Quality Distribution"
)

quality_df = (
    inventory_df["MaterialQuality"]
    .value_counts()
    .reset_index()
)

quality_df.columns = [
    "MaterialQuality",
    "Count"
]

fig2 = px.pie(
    quality_df,
    names="MaterialQuality",
    values="Count",
    hole=0.4,
    title="Material Quality Distribution"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.divider()

# ==================================
# INVENTORY TREND
# ==================================

st.subheader(
    "📈 Inventory Consumption Trend"
)

inventory_df["ProductionDate"] = pd.to_datetime(
    inventory_df["ProductionDate"],
    dayfirst=True
)

trend_df = (
    inventory_df.groupby(
        "ProductionDate"
    )["MaterialConsumed"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    trend_df,
    x="ProductionDate",
    y="MaterialConsumed",
    markers=True,
    title="Daily Material Consumption"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.divider()

# ==================================
# REORDER PLANNING
# ==================================

st.subheader(
    "📦 Reorder Planning"
)

reorder_quantity = (
    avg_daily_consumption
    * lead_time
    * 2
)

col1, col2 = st.columns(2)

col1.metric(
    "Suggested Reorder Qty",
    round(reorder_quantity)
)

col2.metric(
    "Lead Time",
    f"{lead_time} Days"
)

st.divider()

# ==================================
# INVENTORY EFFICIENCY
# ==================================

st.subheader(
    "⚙ Inventory Efficiency"
)

inventory_efficiency = round(
    (
        total_consumption /
        initial_stock
    ) * 100,
    2
)

st.metric(
    "Inventory Utilization %",
    inventory_efficiency
)

st.progress(
    min(
        inventory_efficiency / 100,
        1.0
    )
)

if inventory_efficiency > 80:

    st.success(
        "Excellent inventory utilization."
    )

elif inventory_efficiency > 50:

    st.info(
        "Inventory utilization is acceptable."
    )

else:

    st.warning(
        "Inventory utilization is low."
    )

st.divider()

# ==================================
# TOP CONSUMING MACHINES
# ==================================

st.subheader(
    "🏆 Top Material Consuming Machines"
)

machine_usage = (
    inventory_df.groupby("MachineID")
    ["MaterialConsumed"]
    .sum()
    .reset_index()
    .sort_values(
        by="MaterialConsumed",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    machine_usage,
    use_container_width=True
)

fig4 = px.bar(
    machine_usage,
    x="MachineID",
    y="MaterialConsumed",
    text_auto=True,
    title="Top 10 Material Consuming Machines"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

st.divider()

# ==================================
# RECOMMENDATIONS
# ==================================

st.subheader(
    "🤖 Inventory Recommendations"
)

recommendations = []

if remaining_stock <= reorder_level:

    recommendations.append(
        "Place purchase order immediately."
    )

if days_remaining < lead_time:

    recommendations.append(
        "Stock may run out before next delivery."
    )

if inventory_efficiency < 50:

    recommendations.append(
        "Review inventory holding strategy."
    )

if not recommendations:

    st.success(
        "Inventory levels are optimized."
    )

else:

    for rec in recommendations:

        st.warning(rec)

st.divider()

# ==================================
# EXPORT REPORT
# ==================================

st.subheader("⬇ Export Inventory Report")

csv = inventory_df.to_csv(
    index=False
)

st.download_button(
    label="Download Inventory Report",
    data=csv,
    file_name="inventory_report.csv",
    mime="text/csv"
)

st.divider()

# ==================================
# DATA PREVIEW
# ==================================

st.subheader(
    "📋 Inventory Data Preview"
)

st.dataframe(
    inventory_df[
        [
            "MachineID",
            "ProductionDate",
            "Shift",
            "ProductionQuantity",
            "MaterialConsumed"
        ]
    ].head(20),
    use_container_width=True
)