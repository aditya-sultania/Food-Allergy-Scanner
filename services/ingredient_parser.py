import re


def normalize_ingredient(ingredient):

    normalized = re.sub(r"\(\d+(\.\d+)?%\)", "", ingredient)

    normalized = re.sub(r"\s+", " ", normalized)

    return normalized.strip()


def parse_ingredients(text):

    ingredients = []
    current = []
    parentheses = 0

    for char in text:

        if char == "(":
            parentheses += 1

        elif char == ")":
            parentheses = max(0, parentheses - 1)

        elif char == "," and parentheses == 0:

            ingredient = "".join(current).strip()

            if ingredient:
                ingredients.append({
                    "original": ingredient,
                    "normalized": normalize_ingredient(ingredient)
                })

            current = []
            continue

        current.append(char)

    last = "".join(current).strip()

    if last:
        ingredients.append({
            "original": last,
            "normalized": normalize_ingredient(last)
        })

    return ingredients