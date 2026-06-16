# utils/charts.py

import plotly.express as px

def quality_chart(df):

    fig = px.scatter(
        df,
        x="Temperature",
        y="QualityScore"
    )

    return fig