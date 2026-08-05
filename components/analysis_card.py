import streamlit as st
from components.metrics import show_metrics


def show_analysis(analysis, ingredient_list):

    st.subheader("🧠 AI Analysis")

    if analysis["risk"] == "High":
        st.error("🔴 HIGH RISK")

    elif analysis["risk"] == "Medium":
        st.warning("🟡 MEDIUM RISK")

    else:
        st.success("🟢 LOW RISK")

    show_metrics(
                analysis,
                len(ingredient_list),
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