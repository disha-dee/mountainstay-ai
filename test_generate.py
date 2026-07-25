import os
import requests

API_KEY = os.getenv("GEMINI_API_KEY")

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

payload = {
    "contents": [
        {
            "parts": [
                {
                    "text": "Say hello."
                }
            ]
        }
    ]
}

response = requests.post(
    url,
    headers={
        "Content-Type": "application/json",
        "x-goog-api-key": API_KEY,
    },
    json=payload,
)

print("Status:", response.status_code)
print(response.text)