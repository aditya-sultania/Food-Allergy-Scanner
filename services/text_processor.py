import re


def clean_ocr_text(ocr_result):

    text = " ".join(ocr_result)
    # Replace multiple spaces/newlines
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[\[\]]", "", text)

    text = text.replace("INGREDIENTS", "")
    text = text.replace("Ingredients", "")

    text = text.replace(";", ",")
    text = text.replace(":", ",")
    text = text.replace(".", ",")
    text = text.replace(": ", "")

    # Remove extra spaces
    text = text.strip()

    return text