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
from database.db import initialize_database, save_scan
from components.login import show_login


initialize_database()

st.set_page_config(
    page_title="AI Food Allergy Scanner",
    page_icon="🍎",
    layout="wide"
)

# ---------------- SESSION ---------------- #

if "user" not in st.session_state:
    st.session_state["user"] = None

load_css()

if st.session_state.user is None:

    show_login()

else:
    show_header()

    uploaded_file = st.file_uploader(
        "Upload Product Label",
        type=["jpg", "jpeg", "png"],
    )

    allergies = show_sidebar()

    if not allergies:
        st.warning("Please select at least one allergy before analyzing.")
        st.stop()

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

            if not ingredient_list:
                st.error("No ingredients could be detected. Please upload a clearer image.")
                st.stop()

            # ---------------- AI ANALYSIS ---------------- #

            st.divider()

            gemini = GeminiService()

            with st.spinner("AI is analyzing the ingredient list..."):

                try:
                    analysis = gemini.analyze_ingredients(
                        ingredient_list,
                        allergies
                    )
                except Exception:
                    st.error(
                        "AI analysis is temporarily unavailable. Please try again."
                    )
                    st.stop()
            
            with st.expander("Ingredients"):
                show_ingredients(safe_ingredients,unsafe_ingredients)
            
            show_analysis(analysis, ingredient_list)
            st.success("✅ Analysis Complete")

            save_scan(
                st.session_state.user["id"],
                uploaded_file.name,
                analysis["risk"],
                analysis["summary"],
            )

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

