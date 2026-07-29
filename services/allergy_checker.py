from data.allergens import ALLERGENS


def check_allergens(text, selected_allergies):

    detected = set()

    text = text.lower()

    for allergy in selected_allergies:

        for keyword in ALLERGENS.get(allergy, []):

            if keyword.lower() in text:
                detected.add(keyword)

    return sorted(detected)