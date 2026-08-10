import streamlit as st


def show_ingredients(
    safe_ingredients,
    unsafe_ingredients
):

    st.subheader("📋 Ingredients Found")

    # Unsafe ingredients
    for item in unsafe_ingredients:

        ingredient = item["ingredient"]
        allergy = item["allergy"]

        with st.container(border=True):

            st.markdown(
                f"### 🔴 {ingredient['original']}"
            )

            st.caption(
                f"⚠️ Matches your {allergy} allergy"
            )

    # Safe ingredients
    for ingredient in safe_ingredients:

        with st.container(border=True):

            st.markdown(
                f"### 🟢 {ingredient['original']}"
            )

            st.caption(
                "No selected allergen detected"
            )