import os

import requests
from dotenv import load_dotenv


load_dotenv()


API_KEY = os.getenv("NVIDIA_API_KEY")
BASE_URL = os.getenv("NVIDIA_BASE_URL")
MODEL = os.getenv("NVIDIA_MODEL")


def ask_nemotron(
    question: str,
    context: str
) -> str:
    """
    Send a question and retrieved document context
    to NVIDIA Nemotron.
    """

    if not API_KEY:
        raise ValueError(
            "NVIDIA_API_KEY is not configured."
        )

    if not BASE_URL:
        raise ValueError(
            "NVIDIA_BASE_URL is not configured."
        )

    if not MODEL:
        raise ValueError(
            "NVIDIA_MODEL is not configured."
        )

    url = f"{BASE_URL}/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    prompt = f"""
You are an enterprise document analysis assistant.

Answer the user's question using ONLY the information
provided in the document context below.

If the answer cannot be found in the provided context,
clearly say that the information is not available in
the uploaded document.

Do not invent facts.
Do not use outside knowledge.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}
"""

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2,
        "max_tokens": 500,
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120,
    )

    response.raise_for_status()

    result = response.json()

    return result["choices"][0]["message"]["content"]


if __name__ == "__main__":

    test_context = """
    The course is an 80-hour course covering Large Language
    Models, Prompt Engineering, Retrieval-Augmented Generation,
    AI agents, and GenAI application development.
    """

    question = "What does the course cover?"

    answer = ask_nemotron(
        question,
        test_context
    )

    print("\n--- NEMOTRON ANSWER ---\n")
    print(answer)