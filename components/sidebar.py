import streamlit as st
from database.db import get_allergies, save_allergies, get_recent_scans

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

        profile_changed = set(allergies) != set(saved)

        if st.button(
            "💾 Save Profile",
            use_container_width=True,
            disabled=not profile_changed
        ):

            save_allergies(
                st.session_state.user["id"],
                allergies
            )

            st.success("Profile saved successfully!")
            st.rerun()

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

        st.subheader("📜 Recent Scans")

        history = get_recent_scans(st.session_state.user["id"])

        if history:

            for product, risk, summary, time in history:

                if risk == "High":
                    badge = "🔴 HIGH RISK"
                elif risk == "Medium":
                    badge = "🟡 MEDIUM RISK"
                else:
                    badge = "🟢 LOW RISK"

                with st.container(border=True):
                    st.markdown(f"**{product}**")
                    st.markdown(badge)
                    st.caption(time)

        else:
            st.caption("No scans yet.")

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.user = None

            st.rerun()

    return allergies