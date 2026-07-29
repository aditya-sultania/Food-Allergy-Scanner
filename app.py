import streamlit as st
from services.text_processor import clean_ocr_text
from services.ocr import extract_text
from services.allergy_checker import check_allergens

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

    st.subheader("Detected Text")

    for line in ocr_result:
        st.write(line)

    ocr_text = " ".join(ocr_result)

    detected = check_allergens(
        ocr_text,
        allergies
    )

    st.subheader("Analysis")

    if detected:

        st.error("Unsafe Product")

        for item in detected:
            st.write("•", item)

    else:

        st.success("No selected allergens detected")

    

    clean_text = clean_ocr_text(ocr_result)

    st.subheader("Cleaned OCR Text")

    st.write(clean_text)