import streamlit as st
import pandas as pd
from io import BytesIO

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet

# ==================================
# LOAD DATA
# ==================================

df = pd.read_csv("data/Smart_Manufacturing_Analytics.csv")


# ==================================
# PAGE HEADER
# ==================================

st.title("📄 PDF Report Generator")

st.markdown("""
Generate downloadable Smart Manufacturing reports.
""")

st.divider()

# ==================================
# KPI SUMMARY
# ==================================

col1, col2, col3 = st.columns(3)

col1.metric(
    "Records",
    len(df)
)

col2.metric(
    "Avg Quality",
    round(
        df["QualityScore"].mean(),
        2
    )
)

col3.metric(
    "Failures",
    int(
        df["FailureStatus"].sum()
    )
)

st.divider()

# ==================================
# PDF GENERATION
# ==================================

if st.button("📄 Generate PDF Report"):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    content = []

    # -----------------------------
    # Title
    # -----------------------------

    content.append(
        Paragraph(
            "Smart Manufacturing Analytics Report",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    # -----------------------------
    # Executive Summary
    # -----------------------------

    total_records = len(df)

    avg_quality = round(
        df["QualityScore"].mean(),
        2
    )

    avg_power = round(
        df["PowerConsumption"].mean(),
        2
    )

    total_production = int(
        df["ProductionQuantity"].sum()
    )

    total_failures = int(
        df["FailureStatus"].sum()
    )

    content.append(
        Paragraph(
            "Executive Summary",
            styles["Heading1"]
        )
    )

    summary_text = f"""
    <b>Total Records:</b> {total_records}<br/>
    <b>Average Quality Score:</b> {avg_quality}<br/>
    <b>Average Power Consumption:</b> {avg_power}<br/>
    <b>Total Production Quantity:</b> {total_production}<br/>
    <b>Total Failures:</b> {total_failures}
    """

    content.append(
        Paragraph(
            summary_text,
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # -----------------------------
    # Quality Analysis
    # -----------------------------

    content.append(
        Paragraph(
            "Quality Analysis",
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            f"""
            Average Quality Score: {avg_quality}<br/><br/>
            Manufacturing quality performance
            is evaluated using historical production data.
            """,
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # -----------------------------
    # Energy Analytics
    # -----------------------------

    content.append(
        Paragraph(
            "Energy Analytics",
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            f"""
            Average Power Consumption: {avg_power}<br/><br/>
            Energy utilization is monitored
            to improve operational efficiency.
            """,
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # -----------------------------
    # Maintenance Analysis
    # -----------------------------

    content.append(
        Paragraph(
            "Predictive Maintenance",
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            f"""
            Total Failure Events: {total_failures}<br/><br/>
            Maintenance planning should focus
            on reducing machine failures and downtime.
            """,
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # -----------------------------
    # Recommendations
    # -----------------------------

    content.append(
        Paragraph(
            "Recommendations",
            styles["Heading1"]
        )
    )

    recommendations = """
    • Monitor machine vibration levels.<br/>
    • Reduce excessive downtime.<br/>
    • Improve energy efficiency.<br/>
    • Perform preventive maintenance.<br/>
    • Track quality score trends regularly.
    """

    content.append(
        Paragraph(
            recommendations,
            styles["BodyText"]
        )
    )

    content.append(
        PageBreak()
    )

    content.append(
        Paragraph(
            "End of Report",
            styles["Title"]
        )
    )

    # -----------------------------
    # BUILD PDF
    # -----------------------------

    doc.build(content)

    pdf = buffer.getvalue()

    buffer.close()

    st.success(
        "✅ PDF Report Generated Successfully"
    )

    st.download_button(
        label="📥 Download PDF Report",
        data=pdf,
        file_name="Smart_Manufacturing_Report.pdf",
        mime="application/pdf"
    )