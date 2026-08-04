import streamlit as st


def show_ingredients(ingredient_list):

    st.subheader("📋 Ingredients")

    for ingredient in ingredient_list:

        st.write("•", ingredient["original"])