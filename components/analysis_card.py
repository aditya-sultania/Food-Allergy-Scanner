import streamlit as st
from components.metrics import show_metrics


def show_analysis(analysis, ingredient_list):

    st.subheader("🧠 AI Analysis")

    # Overall status
    if analysis["safe"]:
        st.success("🟢 SAFE TO CONSUME")
    else:
        st.error("🔴 UNSAFE TO CONSUME")

    # Metrics
    show_metrics(
        analysis,
        len(ingredient_list)
    )

    st.divider()

    # Direct allergens
    if analysis.get("direct_allergens"):

        st.markdown("### 🚨 Direct Allergens")

        for allergen in analysis["direct_allergens"]:
            st.error(
                f"🔴 {allergen}"
            )

    # Hidden allergens
    if analysis.get("hidden_allergens"):

        st.markdown("### 🔍 AI-Identified Concerns")

        for allergen in analysis["hidden_allergens"]:
            st.warning(
                f"🟡 {allergen}"
            )

    # Uncertain ingredients
    if analysis.get("uncertain_ingredients"):

        st.markdown("### ❓ Ingredients Requiring Attention")

        for ingredient in analysis["uncertain_ingredients"]:
            st.info(
                f"🔵 {ingredient}"
            )

    
    with st.container(border=True):

        st.markdown("### 📄 Summary")

        st.write(
            analysis["summary"]
        )

    
    with st.container(border=True):

        st.markdown("### 💡 Recommendation")

        st.write(
            analysis["recommendation"]
        )