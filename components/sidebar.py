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


def show_sidebar(uploaded_file):

    with st.sidebar:

        st.header("👤 Allergy Profile")

        allergies = st.multiselect(
            "Select your allergies",
            ALLERGIES,
        )

        st.divider()

        st.subheader("📌 Progress")

        if allergies:
            st.success("✅ Allergies Selected")
        else:
            st.info("⬜ Select Allergies")

        if uploaded_file:
            st.success("✅ Image Uploaded")
        else:
            st.info("⬜ Upload Image")

    return allergies