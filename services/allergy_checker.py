from data.allergens import ALLERGENS


def check_allergens(text, selected_allergies):

    detected = set()

    text = text.lower()

    for allergy in selected_allergies:

        for keyword in ALLERGENS.get(allergy, []):

            if keyword.lower() in text:
                detected.add(keyword)

    return sorted(detected)


def analyze_ingredients(ingredient_list, selected_allergies):

    safe = []
    unsafe = []

    for ingredient in ingredient_list:

        normalized = ingredient["normalized"]

        found = False

        for allergy in selected_allergies:

            keywords = ALLERGENS.get(allergy, [])

            for keyword in keywords:

                if keyword.lower() in normalized.lower():

                    unsafe.append({
                        "ingredient": ingredient,
                        "allergy": allergy,
                        "keyword": keyword
                    })

                    found = True
                    break

            if found:
                break

        if not found:
            safe.append(ingredient)

    return safe, unsafe