import streamlit as st


def show_ingredients(ingredient_list,analysis):

    st.subheader("📋 Ingredients Found")

    unsafe = set()

    for allergen in analysis["direct_allergens"]:
        unsafe.add(allergen.lower())

    for ingredient in ingredient_list:

        name = ingredient["original"]

        with st.container(border=True):

            if any(
                x in name.lower()
                for x in unsafe
            ):
                st.write(f"🔴 {name}")

            else:
                st.write(f"🟢 {name}")