import os
import requests

api_key = os.getenv("GEMINI_API_KEY")

url = "https://generativelanguage.googleapis.com/v1beta/models"

response = requests.get(
    url,
    headers={
        "x-goog-api-key": api_key
    }
)

print("Status:", response.status_code)
print(response.text)