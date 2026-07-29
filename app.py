import streamlit as st
from services.text_processor import (
    clean_ocr_text,
    extract_ingredients_section
)
from services.ocr import extract_text
from services.allergy_checker import check_allergens
from services.allergy_checker import analyze_ingredients
from services.ingredient_parser import parse_ingredients

st.title("🍎 AI Food Allergy Scanner")

allergies = st.multiselect(
    "Select your allergies",
    [
        "Peanut",
        "Milk",
        "Soy",
        "Egg",
        "Gluten"
    ]
)

uploaded_file = st.file_uploader(
    "Upload Food Label",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    st.image(uploaded_file)

    ocr_result = extract_text(uploaded_file)
    
    clean_text = clean_ocr_text(ocr_result)
    
    ingredients = extract_ingredients_section(clean_text)
    ingredient_list = parse_ingredients(ingredients)
        
    st.subheader("Cleaned OCR Text")
    
    st.subheader("📋 Ingredients Found")

    for ingredient in ingredient_list:
        st.write("•", ingredient)

    # detected = check_allergens(
    #     ingredients,
    #     allergies
    # )

    safe, unsafe = analyze_ingredients(ingredient_list,allergies)

    st.subheader("🔍 Analysis")

    if unsafe:
        st.error("Unsafe Product")
        st.subheader("❌ Allergens Found")
        for item in unsafe:
            st.write(
                f"🔴 {item['ingredient']} → {item['allergy']}"
            )

    else:
        st.success("Safe Product")

    st.subheader("✅ Safe Ingredients")
    
    for ingredient in safe:
        st.write("🟢", ingredient)



    # st.subheader("Analysis")

    # if detected:

    #     st.error("Unsafe Product")

    #     for item in detected:
    #         st.write("•", item)

    # else:

    #     st.success("No selected allergens detected")

    

    