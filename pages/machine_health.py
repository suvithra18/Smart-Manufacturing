import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🏭 Machine Health Score Dashboard")

st.markdown("""
Monitor machine condition using
a composite health score.
""")

st.divider()

# df should already be available
# Example:
df = pd.read_csv("data/Smart_Manufacturing_Analytics.csv")


# --------------------------------
# Health Score Calculation
# --------------------------------

health_df = df.copy()

health_df["HealthScore"] = (
    100
    - (health_df["Vibration"] * 3)
    - (health_df["ToolWear"] * 0.5)
    - (health_df["DowntimeMinutes"] * 0.2)
    - ((health_df["Temperature"] - 70).clip(lower=0) * 0.5)
    - (health_df["FailureStatus"] * 15)
)

health_df["HealthScore"] = (
    health_df["HealthScore"]
    .clip(lower=0, upper=100)
    .round(2)
)

# --------------------------------
# Health Category
# --------------------------------

def health_status(score):

    if score >= 80:
        return "Excellent"

    elif score >= 60:
        return "Good"

    elif score >= 40:
        return "Warning"

    else:
        return "Critical"


health_df["HealthStatus"] = (
    health_df["HealthScore"]
    .apply(health_status)
)

# --------------------------------
# KPIs
# --------------------------------

avg_health = round(
    health_df["HealthScore"].mean(),
    2
)

excellent = len(
    health_df[
        health_df["HealthStatus"] == "Excellent"
    ]
)

warning = len(
    health_df[
        health_df["HealthStatus"] == "Warning"
    ]
)

critical = len(
    health_df[
        health_df["HealthStatus"] == "Critical"
    ]
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Average Health", avg_health)
col2.metric("Excellent", excellent)
col3.metric("Warning", warning)
col4.metric("Critical", critical)

st.divider()

# --------------------------------
# Health Distribution
# --------------------------------

st.subheader("📊 Health Status Distribution")

health_counts = (
    health_df["HealthStatus"]
    .value_counts()
    .reset_index()
)

health_counts.columns = [
    "Status",
    "Count"
]

fig1 = px.pie(
    health_counts,
    names="Status",
    values="Count",
    hole=0.4
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.divider()

# --------------------------------
# Machine Ranking
# --------------------------------

st.subheader("🏆 Top Healthy Machines")

top_machines = (
    health_df[
        [
            "MachineID",
            "HealthScore",
            "HealthStatus"
        ]
    ]
    .sort_values(
        by="HealthScore",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    top_machines,
    use_container_width=True
)

st.divider()

# --------------------------------
# Critical Machines
# --------------------------------

st.subheader("🚨 Critical Machines")

critical_df = health_df[
    health_df["HealthStatus"] == "Critical"
]

if len(critical_df) > 0:

    st.dataframe(
        critical_df[
            [
                "MachineID",
                "HealthScore",
                "Temperature",
                "Vibration",
                "ToolWear",
                "DowntimeMinutes"
            ]
        ],
        use_container_width=True
    )

else:

    st.success(
        "No critical machines found."
    )

st.divider()

# --------------------------------
# Health Score Chart
# --------------------------------

st.subheader("📈 Machine Health Scores")

top_chart = (
    health_df[
        [
            "MachineID",
            "HealthScore"
        ]
    ]
    .sort_values(
        by="HealthScore",
        ascending=False
    )
    .head(20)
)

fig2 = px.bar(
    top_chart,
    x="MachineID",
    y="HealthScore",
    title="Top 20 Machine Health Scores"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.divider()

# --------------------------------
# Machine Lookup
# --------------------------------

st.subheader("🔍 Machine Health Lookup")

selected_machine = st.selectbox(
    "Select Machine",
    sorted(
        health_df["MachineID"].unique()
    )
)

machine_data = health_df[
    health_df["MachineID"]
    == selected_machine
]

score = float(
    machine_data["HealthScore"].iloc[0]
)

status = (
    machine_data["HealthStatus"].iloc[0]
)

st.metric(
    "Health Score",
    score
)

if status == "Excellent":
    st.success("Excellent Machine Condition")

elif status == "Good":
    st.info("Machine Operating Normally")

elif status == "Warning":
    st.warning("Maintenance Recommended")

else:
    st.error("Immediate Maintenance Required")

st.divider()

# --------------------------------
# Recommendations
# --------------------------------

st.subheader("🤖 Maintenance Recommendations")

recommendations = []

if critical > 0:
    recommendations.append(
        "Schedule urgent maintenance for critical machines."
    )

if warning > 0:
    recommendations.append(
        "Inspect machines showing warning status."
    )

if avg_health < 70:
    recommendations.append(
        "Overall plant health requires improvement."
    )

if len(recommendations) == 0:

    st.success(
        "Machine fleet is operating efficiently."
    )

else:

    for rec in recommendations:
        st.warning(rec)