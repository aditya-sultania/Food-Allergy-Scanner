import re


def parse_ingredients(text):

    # Split using commas
    ingredients = re.split(r",", text)

    cleaned = []

    for ingredient in ingredients:

        ingredient = ingredient.strip()

        if ingredient:
            cleaned.append(ingredient)

    return cleaned