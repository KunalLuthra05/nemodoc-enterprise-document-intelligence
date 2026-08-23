import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NVIDIA_API_KEY")
BASE_URL = os.getenv("NVIDIA_BASE_URL")
MODEL = os.getenv("NVIDIA_MODEL")


def test_nemotron():
    url = f"{BASE_URL}/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": "Hello Nemotron. Reply with one short sentence confirming that you are connected."
            }
        ],
        "temperature": 0.2,
        "max_tokens": 100,
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120,
    )

    response.raise_for_status()

    result = response.json()

    print("\nNemotron response:")
    print(result["choices"][0]["message"]["content"])


if __name__ == "__main__":
    test_nemotron()