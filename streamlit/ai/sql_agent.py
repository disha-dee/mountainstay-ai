import requests
import streamlit as st

from utils.database import run_query
from ai.prompts import SYSTEM_PROMPT


class SQLAgent:

    def __init__(self):
        self.api_key = st.secrets["GEMINI_API_KEY"]

        self.url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            "gemini-flash-latest:generateContent"
        )

    def generate_sql(self, question: str):

        prompt = f"""{SYSTEM_PROMPT}

User Question:
{question}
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

        if response.status_code != 200:
            raise Exception(response.text)

        sql = (
            response.json()["candidates"][0]["content"]["parts"][0]["text"]
            .replace("```sql", "")
            .replace("```", "")
            .strip()
        )

        return sql

    def execute(self, sql: str):
        return run_query(sql)