import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

df = pd.read_csv(
    "data/Smart_Manufacturing_Analytics.csv"
)

st.title("💬 Advanced Feedback Analytics")

st.markdown(
    """
    Analyze customer and operator feedback.
    """
)

try:

    model = joblib.load(
        "models/nb_model.pkl"
    )

    vectorizer = joblib.load(
        "models/vectorizer.pkl"
    )

    feedback = st.text_area(
        "Enter Feedback"
    )

    if st.button(
        "Analyze Feedback"
    ):

        vector = vectorizer.transform(
            [feedback]
        )

        prediction = model.predict(
            vector
        )

        st.success(
            f"Predicted Category : {prediction[0]}"
        )

except Exception as e:

    st.warning(
        f"Sentiment model not found. {e}"
    )

st.divider()

st.subheader(
    "📊 Feedback Dataset Overview"
)

if "FeedbackText" in df.columns:

    feedback_df = (
        df["FeedbackText"]
        .dropna()
    )

    st.metric(
        "Total Feedback Records",
        len(feedback_df)
    )

    word_counts = (
        feedback_df
        .astype(str)
        .apply(
            lambda x: len(x.split())
        )
    )

    st.metric(
        "Average Words",
        round(
            word_counts.mean(),
            2
        )
    )

    fig = px.histogram(
        word_counts,
        nbins=20,
        title="Feedback Length Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        feedback_df.head(20),
        use_container_width=True
    )

else:

    st.warning(
        "FeedbackText column not found in dataset."
    )