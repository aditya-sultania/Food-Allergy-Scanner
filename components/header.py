import streamlit as st


def show_header():

    st.title("🍎 AI Food Allergy Scanner")

    st.markdown(
        """
        Analyze packaged food ingredients using **OCR + AI** to identify potential allergens based on your allergy profile.
        """
    )

    st.divider()