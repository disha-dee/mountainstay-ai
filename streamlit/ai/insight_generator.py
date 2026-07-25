import requests
import streamlit as st


class InsightGenerator:
    def __init__(self):
        self.api_key = st.secrets["GEMINI_API_KEY"]

        self.url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            "gemini-flash-latest:generateContent"
        )

    def generate(self, question: str, data: str):

        prompt = f"""
You are a senior business analyst for MountainStay AI.

User Question:
{question}

SQL Result:
{data}

Instructions:
- Explain the SQL result in simple English.
- Never mention SQL or databases.
- Keep the response under 150 words.
- Give one useful business recommendation.
"""

        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        }

        response = requests.post(
            self.url,
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": self.api_key,
            },
            json=payload,
            timeout=60,
        )

        response.raise_for_status()

        result = response.json()

        return result["candidates"][0]["content"]["parts"][0]["text"]