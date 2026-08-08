import streamlit as st
from components.metrics import show_metrics


def show_analysis(analysis, ingredient_list):

    st.subheader("🧠 AI Analysis")

    if analysis["safe"]:
        st.success("🟢 SAFE TO CONSUME")
    else:
        st.error("🔴 UNSAFE TO CONSUME")

    show_metrics(
                analysis,
                len(ingredient_list),
            )

    st.divider()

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