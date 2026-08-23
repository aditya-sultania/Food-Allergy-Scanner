import streamlit as st
from database.db import get_allergies, save_allergies

ALLERGIES = [
    "Milk",
    "Soy",
    "Egg",
    "Peanut",
    "Gluten",
    "Tree Nuts",
    "Fish",
    "Shellfish",
    "Sesame",
]


def show_sidebar():

    with st.sidebar:

        st.header("👤 User Profile")

        st.caption(
            f"Welcome, **{st.session_state.user['username']}**"
        )

        st.divider()

        st.subheader("⚠ Allergy Profile")

        saved = get_allergies(
            st.session_state.user["id"]
        )

        allergies = st.multiselect(
            "Select your allergies",
            ALLERGIES,
            default=saved,
            help="These allergies will be used by the AI when analyzing products."
        )

        if st.button(
            "💾 Save Profile",
            use_container_width=True
        ):

            save_allergies(
                st.session_state.user["id"],
                allergies
            )

            st.success("Allergy profile saved!")

        st.divider()

        st.subheader("💡 Tips")

        st.markdown(
            """
            - Use a clear image of the ingredient label
            - Make sure the text is readable
            - Include the complete ingredient list
            - Always verify AI results with the product packaging
            """
        )

        st.divider()

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.user = None

            st.rerun()

    return allergies