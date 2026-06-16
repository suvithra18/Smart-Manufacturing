import streamlit as st
from pages.db_connection import get_predictions

st.title("🗄 Database Records")

try:

    df = get_predictions()

    if not df.empty:

        st.dataframe(
            df,
            use_container_width=True
        )

    else:

        st.info(
            "No records found in database."
        )

except Exception as e:

    st.error(
        f"Database Error: {e}"
    )