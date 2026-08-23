import streamlit as st


def show_ingredients(safe_ingredients, unsafe_ingredients):

    st.subheader("📋 Ingredients Found")

    # Show unsafe ingredients first
    if unsafe_ingredients:

        st.markdown("#### ⚠️ Potential Allergens")

        for item in unsafe_ingredients:

            ingredient = item["ingredient"]
            allergy = item["allergy"]

            with st.container(border=True):

                st.markdown(
                    f"### 🔴 {ingredient['original']}"
                )

                st.caption(
                    f"Matches your **{allergy}** allergy"
                )

    else:

        st.success("🟢 No direct allergen matches detected")

    # Full ingredient list
    with st.expander(
        f"📄 View all {len(safe_ingredients) + len(unsafe_ingredients)} ingredients"
    ):

        for item in unsafe_ingredients:

            st.write(
                f"🔴 {item['ingredient']['original']}"
            )

        for ingredient in safe_ingredients:

            st.write(
                f"🟢 {ingredient['original']}"
            )