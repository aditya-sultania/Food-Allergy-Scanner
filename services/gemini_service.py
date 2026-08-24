import os
import json
import re
import streamlit as st
from dotenv import load_dotenv
from google import genai
from prompts.allergy_prompt import build_prompt

load_dotenv()

try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except Exception:
    API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.6-flash"   


class GeminiService:

    def analyze_ingredients(self, ingredients, allergies):

        prompt = build_prompt(ingredients, allergies)

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        print("\n========== GEMINI RESPONSE ==========\n")
        print(response.text)
        print("\n=====================================\n")

        return self.parse_response(response.text)

    

    def parse_response(self, text):

        text = text.strip()

        text = re.sub(r"^```json", "", text)
        text = re.sub(r"^```", "", text)
        text = re.sub(r"```$", "", text)

        return json.loads(text.strip())
    