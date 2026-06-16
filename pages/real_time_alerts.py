import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.title("🚨 Real-Time Alert Engine")

# Load data
df = pd.read_csv("data/Smart_Manufacturing_Analytics.csv")

st.write("Dataset Preview")
st.dataframe(df.head())

# =====================
# ALERT THRESHOLDS
# =====================

TEMP_LIMIT = 90
PRESSURE_LIMIT = 70
VIBRATION_LIMIT = 8
TOOLWEAR_LIMIT = 80
DOWNTIME_LIMIT = 60

alerts = []

# =====================
# GENERATE ALERTS
# =====================

for _, row in df.iterrows():

    if row["Temperature"] > TEMP_LIMIT:
        alerts.append({
            "MachineID": row["MachineID"],
            "Alert": "High Temperature",
            "Value": row["Temperature"],
            "Severity": "High",
            "Timestamp": datetime.now()
        })

    if row["Pressure"] > PRESSURE_LIMIT:
        alerts.append({
            "MachineID": row["MachineID"],
            "Alert": "High Pressure",
            "Value": row["Pressure"],
            "Severity": "Medium",
            "Timestamp": datetime.now()
        })

    if row["Vibration"] > VIBRATION_LIMIT:
        alerts.append({
            "MachineID": row["MachineID"],
            "Alert": "Excessive Vibration",
            "Value": row["Vibration"],
            "Severity": "Critical",
            "Timestamp": datetime.now()
        })

# =====================
# CREATE ALERT DATAFRAME
# =====================

alerts_df = pd.DataFrame(alerts)

# =====================
# KPI CARDS
# =====================

total_alerts = len(alerts_df)

critical_alerts = len(
    alerts_df[alerts_df["Severity"] == "Critical"]
) if not alerts_df.empty else 0

high_alerts = len(
    alerts_df[alerts_df["Severity"] == "High"]
) if not alerts_df.empty else 0

medium_alerts = len(
    alerts_df[alerts_df["Severity"] == "Medium"]
) if not alerts_df.empty else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Alerts", total_alerts)
col2.metric("Critical", critical_alerts)
col3.metric("High", high_alerts)
col4.metric("Medium", medium_alerts)

# =====================
# ALERT CHART
# =====================

st.subheader("📈 Alert Distribution")

if not alerts_df.empty:

    severity_counts = (
        alerts_df["Severity"]
        .value_counts()
        .reset_index()
    )

    severity_counts.columns = [
        "Severity",
        "Count"
    ]

    fig = px.pie(
        severity_counts,
        values="Count",
        names="Severity",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.info("No alerts found")

# =====================
# ALERT TABLE
# =====================

st.subheader("⚠ Active Alerts")

if not alerts_df.empty:
    st.dataframe(
        alerts_df,
        use_container_width=True
    )
else:
    st.success(
        "No active alerts"
    )

# =====================
# DOWNLOAD REPORT
# =====================

if not alerts_df.empty:

    csv = alerts_df.to_csv(
        index=False
    )

    st.download_button(
        "⬇ Download Alert Report",
        csv,
        "alerts.csv",
        "text/csv"
    )