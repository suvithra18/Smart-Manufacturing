import streamlit as st

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Smart Manufacturing Analytics",
    page_icon="🏭",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.feature-card {
    background: white;
    border-radius: 18px;
    padding: 25px;
    min-height: 230px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    transition: 0.3s;
    margin-bottom: 20px;
}

.feature-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 20px rgba(0,0,0,0.15);
}

.card-title {
    font-size: 24px;
    font-weight: 700;
    color: #0f4c81;
    margin-bottom: 15px;
}

.card-desc {
    font-size: 18px;
    color: #475569;
    line-height: 1.6;
}

.tech-box {
    background: #eef4ff;
    padding: 12px;
    border-radius: 10px;
    margin-bottom: 10px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================

st.title("🏭 Smart Manufacturing Analytics Platform")

st.markdown("""
Analyze production performance, machine health, energy consumption,
quality metrics, and predictive insights using Data Analytics and
Machine Learning.
""")

st.divider()

# =========================
# FEATURE CARDS
# =========================

row1_col1, row1_col2, row1_col3 = st.columns(3)

with row1_col1:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">📊 Manufacturing Dashboard</div>
        <div class="card-desc">
            Monitor production KPIs, OEE, downtime trends,
            quality metrics, and operational performance.
        </div>
    </div>
    """, unsafe_allow_html=True)

with row1_col2:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">🤖 Machine Clustering</div>
        <div class="card-desc">
            Group machines based on operational conditions
            using K-Means clustering techniques.
        </div>
    </div>
    """, unsafe_allow_html=True)

with row1_col3:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">⚡ Energy Analytics</div>
        <div class="card-desc">
            Analyze energy consumption patterns and identify
            opportunities for optimization.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ------------------------

row2_col1, row2_col2, row2_col3 = st.columns(3)

with row2_col1:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">🎯 Quality Prediction</div>
        <div class="card-desc">
            Predict defective products using classification
            algorithms and machine learning models.
        </div>
    </div>
    """, unsafe_allow_html=True)

with row2_col2:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">🔧 Predictive Maintenance</div>
        <div class="card-desc">
            Detect potential machine failures before
            breakdown using predictive analytics.
        </div>
    </div>
    """, unsafe_allow_html=True)

with row2_col3:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">🕒 Shift Analysis</div>
        <div class="card-desc">
            Compare productivity and quality performance
            across Morning, Evening, and Night shifts.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ------------------------

row3_col1, row3_col2, row3_col3 = st.columns(3)

with row3_col1:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">📈 Quality Score Prediction</div>
        <div class="card-desc">
            Forecast quality scores using regression models
            and performance indicators.
        </div>
    </div>
    """, unsafe_allow_html=True)

with row3_col2:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">🔍 Root Cause Analysis</div>
        <div class="card-desc">
            Identify factors influencing quality issues,
            downtime, and machine failures.
        </div>
    </div>
    """, unsafe_allow_html=True)

with row3_col3:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">💬 Feedback Analytics</div>
        <div class="card-desc">
            Analyze operator feedback and maintenance notes
            using NLP techniques.
        </div>
    </div>
    """, unsafe_allow_html=True)

# =========================
# ML TECH STACK
# =========================

st.divider()

st.subheader("🤖 Machine Learning & Data Science Techniques")

col1, col2 = st.columns(2)

tech_stack_1 = [
    "Train/Test Split",
    "MAE, MSE, RMSE, R²",
    "Decision Tree",
    "Random Forest",
    "K-Nearest Neighbors (KNN)"
]

tech_stack_2 = [
    "Support Vector Machine (SVM)",
    "Naive Bayes",
    "K-Means Clustering",
    "Principal Component Analysis (PCA)",
    "Neural Networks"
]

with col1:
    for tech in tech_stack_1:
        st.markdown(
            f'<div class="tech-box">✅ {tech}</div>',
            unsafe_allow_html=True
        )

with col2:
    for tech in tech_stack_2:
        st.markdown(
            f'<div class="tech-box">✅ {tech}</div>',
            unsafe_allow_html=True
        )

# =========================
# TECHNOLOGY STACK
# =========================

st.divider()

st.subheader("🛠️ Technology Stack")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.info("""
    **Programming**
    
    • Python
    
    • Pandas
    
    • NumPy
    """)

with c2:
    st.info("""
    **Visualization**
    
    • Plotly
    
    • Matplotlib
    
    • Seaborn
    """)

with c3:
    st.info("""
    **Machine Learning**
    
    • Scikit-Learn
    
    • Classification
    
    • Regression
    
    • Clustering
    """)

with c4:
    st.info("""
    **Deployment**
    
    • Streamlit
    
    • EDA
    
    • Feature Engineering
    """)

# =========================
# FOOTER
# =========================

st.divider()

st.success(
    "🚀 Industry 4.0 Manufacturing Analytics Solution with Data Science & Machine Learning"
)