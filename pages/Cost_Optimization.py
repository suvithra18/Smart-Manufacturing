import streamlit as st
import pandas as pd
import plotly.express as px

# ==============================
# LOAD DATA
# ==============================

df = pd.read_csv("data/Smart_Manufacturing_Analytics.csv")

#df = st.session_state["df"]

# ==============================
# PAGE HEADER
# ==============================

st.title("💰 Cost Optimization Dashboard")

st.markdown("""
Analyze manufacturing costs and identify opportunities for optimization.
""")

st.divider()

# ==============================
# SIDEBAR CONFIGURATION
# ==============================

st.sidebar.header("⚙️ Cost Configuration")

electricity_rate = st.sidebar.number_input(
    "Electricity Cost (₹/kWh)",
    min_value=1.0,
    value=8.0
)

labor_cost_per_unit = st.sidebar.number_input(
    "Labor Cost Per Unit (₹)",
    min_value=1.0,
    value=20.0
)

# ==============================
# COST CALCULATIONS
# ==============================

cost_df = df.copy()

cost_df["EnergyCost"] = (
    cost_df["PowerConsumption"]
    * electricity_rate
)

cost_df["LaborCost"] = (
    cost_df["ProductionQuantity"]
    * labor_cost_per_unit
)

cost_df["TotalCost"] = (
    cost_df["MaintenanceCost"]
    + cost_df["EnergyCost"]
    + cost_df["LaborCost"]
)

# ==============================
# KPI CARDS
# ==============================

total_cost = round(
    cost_df["TotalCost"].sum(),
    2
)

maintenance_cost = round(
    cost_df["MaintenanceCost"].sum(),
    2
)

energy_cost = round(
    cost_df["EnergyCost"].sum(),
    2
)

labor_cost = round(
    cost_df["LaborCost"].sum(),
    2
)

production_qty = cost_df[
    "ProductionQuantity"
].sum()

cost_per_unit = round(
    total_cost / production_qty,
    2
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Total Cost",
    f"₹ {total_cost:,.0f}"
)

col2.metric(
    "🔧 Maintenance",
    f"₹ {maintenance_cost:,.0f}"
)

col3.metric(
    "⚡ Energy",
    f"₹ {energy_cost:,.0f}"
)

col4.metric(
    "📦 Cost / Unit",
    f"₹ {cost_per_unit}"
)

st.divider()

# ==============================
# COST BREAKDOWN
# ==============================

st.subheader("📊 Cost Breakdown")

breakdown_df = pd.DataFrame({
    "Category": [
        "Maintenance",
        "Energy",
        "Labor"
    ],
    "Cost": [
        maintenance_cost,
        energy_cost,
        labor_cost
    ]
})

fig1 = px.pie(
    breakdown_df,
    names="Category",
    values="Cost",
    hole=0.45,
    title="Manufacturing Cost Distribution"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.divider()

# ==============================
# SHIFT-WISE COST ANALYSIS
# ==============================

st.subheader("🏭 Shift-wise Cost Analysis")

shift_cost = (
    cost_df.groupby("Shift")
    .agg({"TotalCost": "sum"})
    .reset_index()
)

fig2 = px.bar(
    shift_cost,
    x="Shift",
    y="TotalCost",
    color="Shift",
    text_auto=True,
    title="Cost by Shift"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.divider()

# ==============================
# COST VS PRODUCTION
# ==============================

st.subheader("📈 Cost vs Production")

fig3 = px.scatter(
    cost_df,
    x="ProductionQuantity",
    y="TotalCost",
    color="Shift",
    size="TotalCost",
    hover_data=["MachineID"],
    title="Production Quantity vs Cost"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.divider()

# ==============================
# TOP COSTLY MACHINES
# ==============================

st.subheader("🚨 Top Costly Machines")

machine_cost = (
    cost_df.groupby("MachineID")
    .agg({"TotalCost": "sum"})
    .reset_index()
    .sort_values(
        by="TotalCost",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    machine_cost,
    use_container_width=True
)

st.divider()

# ==============================
# MACHINE COST CHART
# ==============================

st.subheader("🏭 Top Machine Cost Ranking")

fig4 = px.bar(
    machine_cost,
    x="MachineID",
    y="TotalCost",
    text_auto=True,
    title="Highest Cost Machines"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

st.divider()

# ==============================
# DAILY COST TREND
# ==============================

if "ProductionDate" in cost_df.columns:

    st.subheader("📅 Daily Cost Trend")

    trend_df = (
        cost_df.groupby(
            "ProductionDate"
        )["TotalCost"]
        .sum()
        .reset_index()
    )

    fig5 = px.line(
        trend_df,
        x="ProductionDate",
        y="TotalCost",
        markers=True,
        title="Daily Manufacturing Cost Trend"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

    st.divider()

# ==============================
# MACHINE LOOKUP
# ==============================

st.subheader("🔍 Machine Cost Lookup")

selected_machine = st.selectbox(
    "Select Machine",
    sorted(
        cost_df["MachineID"].unique()
    )
)

machine_data = cost_df[
    cost_df["MachineID"]
    == selected_machine
]

machine_total_cost = round(
    machine_data["TotalCost"].sum(),
    2
)

machine_energy_cost = round(
    machine_data["EnergyCost"].sum(),
    2
)

machine_maintenance_cost = round(
    machine_data["MaintenanceCost"].sum(),
    2
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Cost",
    f"₹ {machine_total_cost:,.0f}"
)

col2.metric(
    "Energy Cost",
    f"₹ {machine_energy_cost:,.0f}"
)

col3.metric(
    "Maintenance",
    f"₹ {machine_maintenance_cost:,.0f}"
)

st.divider()

# ==============================
# RECOMMENDATIONS
# ==============================

st.subheader("🤖 Cost Optimization Recommendations")

recommendations = []

if energy_cost > maintenance_cost:

    recommendations.append(
        "Energy costs are higher than maintenance costs. Consider energy-efficient machine scheduling."
    )

if cost_per_unit > 100:

    recommendations.append(
        "Cost per unit is high. Improve production efficiency and reduce downtime."
    )

high_cost_shift = (
    shift_cost.loc[
        shift_cost["TotalCost"].idxmax()
    ]["Shift"]
)

recommendations.append(
    f"Review operational efficiency in the {high_cost_shift} shift."
)

if total_cost > 1000000:

    recommendations.append(
        "Total manufacturing cost is significantly high. Conduct a plant-wide cost audit."
    )

for rec in recommendations:
    st.warning(rec)

st.divider()

# ==============================
# EXPORT REPORT
# ==============================

st.subheader("⬇ Export Cost Report")

csv = cost_df.to_csv(
    index=False
)

st.download_button(
    label="Download Cost Report",
    data=csv,
    file_name="cost_optimization_report.csv",
    mime="text/csv"
)

st.divider()

# ==============================
# DATA PREVIEW
# ==============================

st.subheader("📋 Cost Dataset Preview")

st.dataframe(
    cost_df[
        [
            "MachineID",
            "Shift",
            "ProductionQuantity",
            "MaintenanceCost",
            "EnergyCost",
            "LaborCost",
            "TotalCost"
        ]
    ].head(20),
    use_container_width=True
)