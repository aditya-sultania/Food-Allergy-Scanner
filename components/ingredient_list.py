import streamlit as st


def show_ingredients(ingredient_list, analysis):

    st.subheader("📋 Ingredients")

    for ingredient in ingredient_list:
        with st.container(border=True):
            st.markdown(
                f"### 🧾 {ingredient['original']}"
            )

    # lookup = {}

    # for item in analysis.get("ingredients", []):
    #     lookup[item["name"].lower()] = item