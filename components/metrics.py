import streamlit as st


def show_metrics(analysis, ingredient_count):

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Risk Level",
            analysis["risk"],
        )

    with col2:

        st.metric(
            "Ingredients",
            ingredient_count,
        )

    with col3:

        st.metric(
            "Detected Allergens",
            len(analysis["direct_allergens"]),
        )