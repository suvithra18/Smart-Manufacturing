import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# ===================================
# LOAD DATA
# ===================================

df = pd.read_csv("data/Smart_Manufacturing_Analytics.csv")

# ===================================
# PAGE HEADER
# ===================================

st.title("📈 Quality Forecasting")

st.markdown("""
Forecast future manufacturing quality
based on historical quality scores.
""")

st.divider()

# ===================================
# PREPARE DATA
# ===================================

forecast_df = df.copy()

forecast_df["ProductionDate"] = pd.to_datetime(
    forecast_df["ProductionDate"],
    dayfirst=True
)

quality_trend = (
    forecast_df.groupby(
        "ProductionDate"
    )["QualityScore"]
    .mean()
    .reset_index()
    .sort_values(
        "ProductionDate"
    )
)

# ===================================
# HISTORICAL TREND
# ===================================

st.subheader("📊 Historical Quality Trend")

fig1 = px.line(
    quality_trend,
    x="ProductionDate",
    y="QualityScore",
    markers=True,
    title="Historical Quality Trend"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.divider()

# ===================================
# FORECAST SETTINGS
# ===================================

st.subheader("⚙️ Forecast Configuration")

forecast_days = st.slider(
    "Forecast Days",
    min_value=7,
    max_value=30,
    value=14
)

# ===================================
# FORECAST CALCULATION
# ===================================

last_date = (
    quality_trend[
        "ProductionDate"
    ].max()
)

rolling_avg = (
    quality_trend[
        "QualityScore"
    ]
    .tail(7)
    .mean()
)

future_dates = pd.date_range(
    start=last_date + pd.Timedelta(days=1),
    periods=forecast_days
)

forecast_values = np.repeat(
    rolling_avg,
    forecast_days
)

future_df = pd.DataFrame(
    {
        "ProductionDate": future_dates,
        "QualityScore": forecast_values
    }
)

# ===================================
# FORECAST VISUALIZATION
# ===================================

st.subheader("🔮 Forecasted Quality Scores")

combined_df = pd.concat(
    [
        quality_trend.assign(
            Type="Historical"
        ),
        future_df.assign(
            Type="Forecast"
        )
    ]
)

fig2 = px.line(
    combined_df,
    x="ProductionDate",
    y="QualityScore",
    color="Type",
    markers=True,
    title="Historical vs Forecast Quality"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.divider()

# ===================================
# KPI CARDS
# ===================================

current_quality = round(
    quality_trend[
        "QualityScore"
    ].iloc[-1],
    2
)

forecast_quality = round(
    rolling_avg,
    2
)

quality_change = round(
    forecast_quality
    - current_quality,
    2
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Current Quality",
    current_quality
)

col2.metric(
    "Forecast Quality",
    forecast_quality
)

col3.metric(
    "Expected Change",
    quality_change
)

st.divider()

# ===================================
# FORECAST TABLE
# ===================================

st.subheader("📋 Forecast Data")

st.dataframe(
    future_df,
    use_container_width=True
)

st.divider()

# ===================================
# MONTHLY QUALITY ANALYSIS
# ===================================

st.subheader("📅 Monthly Quality Analysis")

monthly_quality = (
    forecast_df.groupby(
        forecast_df["ProductionDate"].dt.month
    )["QualityScore"]
    .mean()
    .reset_index()
)

monthly_quality.columns = [
    "Month",
    "AverageQuality"
]

fig3 = px.bar(
    monthly_quality,
    x="Month",
    y="AverageQuality",
    text_auto=True,
    title="Monthly Average Quality Score"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.divider()

# ===================================
# QUALITY DISTRIBUTION
# ===================================

st.subheader("📊 Quality Score Distribution")

fig4 = px.histogram(
    forecast_df,
    x="QualityScore",
    nbins=20,
    title="Quality Score Distribution"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

st.divider()

# ===================================
# BEST & WORST DAYS
# ===================================

st.subheader("🏆 Quality Performance Highlights")

best_day = quality_trend.loc[
    quality_trend["QualityScore"].idxmax()
]

worst_day = quality_trend.loc[
    quality_trend["QualityScore"].idxmin()
]

col1, col2 = st.columns(2)

with col1:
    st.success(
        f"""
        Best Day

        Date: {best_day['ProductionDate'].date()}
        
        Quality: {best_day['QualityScore']:.2f}
        """
    )

with col2:
    st.error(
        f"""
        Worst Day

        Date: {worst_day['ProductionDate'].date()}
        
        Quality: {worst_day['QualityScore']:.2f}
        """
    )

st.divider()

# ===================================
# QUALITY TARGET TRACKER
# ===================================

st.subheader("🎯 Quality Target Tracker")

target_quality = st.slider(
    "Target Quality Score",
    50,
    100,
    85
)

achievement_rate = round(
    (
        len(
            forecast_df[
                forecast_df["QualityScore"]
                >= target_quality
            ]
        )
        /
        len(forecast_df)
    ) * 100,
    2
)

st.metric(
    "Target Achievement %",
    f"{achievement_rate}%"
)

st.progress(
    min(
        achievement_rate / 100,
        1.0
    )
)

st.divider()

# ===================================
# RECOMMENDATIONS
# ===================================

st.subheader("🤖 Quality Recommendations")

if forecast_quality >= 85:

    st.success(
        "Quality forecast is excellent. Maintain current production strategy."
    )

elif forecast_quality >= 70:

    st.info(
        "Quality remains stable. Continue monitoring production conditions."
    )

else:

    st.warning(
        "Quality decline predicted. Investigate machine health and process parameters."
    )

low_quality_days = future_df[
    future_df["QualityScore"] < 70
]

if len(low_quality_days) > 0:

    st.warning(
        f"{len(low_quality_days)} forecast days may experience low quality."
    )

if quality_change < 0:

    st.warning(
        "Forecast indicates a downward quality trend."
    )

elif quality_change > 0:

    st.success(
        "Forecast indicates improving quality performance."
    )

st.divider()

# ===================================
# DOWNLOAD REPORT
# ===================================

st.subheader("⬇ Download Forecast Report")

csv = future_df.to_csv(
    index=False
)

st.download_button(
    label="Download Forecast Report",
    data=csv,
    file_name="quality_forecast_report.csv",
    mime="text/csv"
)