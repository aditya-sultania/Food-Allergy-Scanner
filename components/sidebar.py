import streamlit as st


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

        st.caption("Guest User")

        st.divider()

        st.subheader("⚠ Allergy Profile")

        allergies = st.multiselect(
            "Select your allergies",
            ALLERGIES,
            help="These allergies will be used by the AI when analyzing products."
        )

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

        st.info(
            "Login functionality will be added later so your allergy profile can be saved."
        )

    return allergies