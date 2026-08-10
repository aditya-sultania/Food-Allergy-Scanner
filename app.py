import streamlit as st
from services.text_processor import (
    clean_ocr_text,
    extract_ingredients_section
)
from services.ocr import extract_text
from services.allergy_checker import check_allergens
from services.allergy_checker import analyze_ingredients
from services.ingredient_parser import parse_ingredients
from services.gemini_service import GeminiService
from components.header import show_header
from components.sidebar import show_sidebar
from components.ingredient_list import show_ingredients
from components.analysis_card import show_analysis
from utils.styles import load_css

st.set_page_config(
    page_title="AI Food Allergy Scanner",
    page_icon="🍎",
    layout="wide"
)

load_css()

show_header()

uploaded_file = st.file_uploader(
    "Upload Product Label",
    type=["jpg", "jpeg", "png"],
)

allergies = show_sidebar()


if uploaded_file:

    st.image(
        uploaded_file,
        use_container_width=True
    )

    analyze = st.button(
        "🔍 Analyze Product",
        type="primary",
        use_container_width=True,
        disabled=(
            uploaded_file is None
            or len(allergies) == 0
        )
    )

    if analyze:

        st.subheader("🔍 OCR Processing")

        with st.spinner("Reading ingredients..."):

            ocr_result = extract_text(uploaded_file)

            clean_text = clean_ocr_text(ocr_result)

            ingredients_text = extract_ingredients_section(clean_text)

            ingredient_list = parse_ingredients(
                ingredients_text
            )

            safe_ingredients, unsafe_ingredients = analyze_ingredients(
                ingredient_list,
                allergies
            )

        st.success("✅ OCR Completed")

        st.write(f"Detected **{len(ingredient_list)}** ingredients.")

        # ---------------- AI ANALYSIS ---------------- #

        st.divider()

        gemini = GeminiService()

        with st.spinner("AI is analyzing the ingredient list..."):

            analysis = gemini.analyze_ingredients(
                ingredient_list,
                allergies,
            )

        
        
        with st.expander("Ingredients"):
            show_ingredients(safe_ingredients,unsafe_ingredients)
        
        show_analysis(analysis, ingredient_list)

        # ---------------- ALLERGENS ---------------- #

        if analysis["direct_allergens"]:

            with st.container(border=True):

                st.markdown("### 🚨 Direct Allergens")

                for allergen in analysis["direct_allergens"]:

                    st.error(allergen)

        if analysis["hidden_allergens"]:

            with st.container(border=True):

                st.markdown("### ⚠ Hidden Allergens")

                for allergen in analysis["hidden_allergens"]:

                    st.warning(allergen)

        if analysis["uncertain_ingredients"]:

            with st.container(border=True):

                st.markdown("### ❓ Ingredients Requiring Attention")

                for item in analysis["uncertain_ingredients"]:

                    st.info(item)


        st.success("✅ Analysis Complete")

        # ---------------- DEBUG ---------------- #

        with st.expander("🔧 Debug Information"):

            st.markdown("### OCR Output")
            st.write(ocr_result)

            st.markdown("### Cleaned Text")
            st.write(clean_text)

            st.markdown("### Ingredients Text")
            st.write(ingredients_text)

            st.markdown("### Parsed Ingredients")
            st.write(ingredient_list)

            st.markdown("### AI Response")
            st.write(analysis)

