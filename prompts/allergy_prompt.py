def build_prompt(ingredients, allergies):

    ingredient_text = "\n".join(
        f"- {item['normalized']}" for item in ingredients
    )

    allergy_text = ", ".join(allergies)

    return f"""
You are a certified food allergist and food safety expert.

Your task is to analyze a product's ingredient list for someone with food allergies.

User Allergies:
{allergy_text}

Ingredients:
{ingredient_text}

Instructions:

1. Identify ingredients that directly match the user's allergies.
2. Identify hidden allergens (for example, Casein → Milk, Albumin → Egg).
3. Mention ingredients that are ambiguous (for example, Lecithin could be soy or sunflower).
4. Assign a risk level: Low, Medium, or High.
5. Explain your reasoning.
6. Give practical advice.

Return ONLY valid JSON.

JSON format:

{{
  "safe": true,
  "risk": "Low",
  "direct_allergens": [],
  "hidden_allergens": [],
  "uncertain_ingredients": [],
  "summary": "",
  "recommendation": ""
}}
"""