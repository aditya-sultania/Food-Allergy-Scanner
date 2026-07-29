import re


def clean_ocr_text(ocr_result):

    text = " ".join(ocr_result)
    # Replace multiple spaces/newlines
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[\[\]]", "", text)

    text = text.replace("INGREDIENTS", "")
    text = text.replace("Ingredients", "")
    text = text.replace("INGREDIENTS:", "")
    text = text.replace("Ingredients:", "")

    text = text.replace(";", ",")
    text = text.replace(".", ",")
    

    # Remove extra spaces
    text = text.strip()

    return text


def extract_ingredients_section(text):

    stop_words = [
        "CONTAINS",
        "NUTRITION",
        "NUTRITIONAL",
        "STORAGE",
        "BEST BEFORE",
        "MANUFACTURED",
        "MARKETED",
        "FSSAI"
    ]

    end = len(text)

    upper_text = text.upper()

    for word in stop_words:

        position = upper_text.find(word)

        if position != -1:
            end = min(end, position)

    return text[:end].strip()