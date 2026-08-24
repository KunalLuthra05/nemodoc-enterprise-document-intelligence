import os

import requests
from dotenv import load_dotenv


load_dotenv()


API_KEY = os.getenv("NVIDIA_API_KEY")
BASE_URL = os.getenv("NVIDIA_BASE_URL")
MODEL = os.getenv("NVIDIA_MODEL")


def ask_nemotron(
    question: str,
    context: str,
    chat_history: list[dict] | None = None
) -> str:
    """
    Send a question, document context, and conversation
    history to NVIDIA Nemotron.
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

    # ---------------------------------------------------------
    # System instructions
    # ---------------------------------------------------------

    system_message = """
You are NeMoDoc, an enterprise document analysis assistant.

Your job is to answer the user's questions using the
information available in the uploaded document.

IMPORTANT RULES:

1. Use the provided document context as the primary source
   of factual information.

2. Do not invent facts.

3. Do not use outside knowledge to answer questions about
   the uploaded document.

4. If the answer cannot be found in the provided document
   context, clearly say that the information is not available
   in the uploaded document.

5. Use the previous conversation to understand follow-up
   questions and references such as "it", "that", "this",
   or "the previous topic".

6. Conversation history provides context for understanding
   the user's question, but it must not override the
   information contained in the uploaded document.

7. Answer naturally and conversationally.

DOCUMENT CONTEXT:
""" + context

    # ---------------------------------------------------------
    # Build messages
    # ---------------------------------------------------------

    messages = [
        {
            "role": "system",
            "content": system_message
        }
    ]

    # ---------------------------------------------------------
    # Add previous conversation
    # ---------------------------------------------------------

    if chat_history:

        for message in chat_history:

            role = message.get("role")
            content = message.get("content")

            if role in ["user", "assistant"] and content:

                messages.append(
                    {
                        "role": role,
                        "content": content
                    }
                )

    # ---------------------------------------------------------
    # Add current question
    # ---------------------------------------------------------

    messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # ---------------------------------------------------------
    # API payload
    # ---------------------------------------------------------

    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": 500,
    }

    # ---------------------------------------------------------
    # Send request
    # ---------------------------------------------------------

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120,
    )

    response.raise_for_status()

    result = response.json()

    return result["choices"][0]["message"]["content"]


# ============================================================
# STANDALONE TEST
# ============================================================

if __name__ == "__main__":

    test_context = """
    The course is an 80-hour course covering Large Language
    Models, Prompt Engineering, Retrieval-Augmented Generation,
    AI agents, and GenAI application development.
    """

    test_history = [
        {
            "role": "user",
            "content": "What does the course cover?"
        },
        {
            "role": "assistant",
            "content": (
                "The course covers Large Language Models, "
                "Prompt Engineering, RAG, AI agents, and "
                "GenAI application development."
            )
        }
    ]

    question = "How long is the course?"

    answer = ask_nemotron(
        question,
        test_context,
        test_history
    )

    print(
        "\n--- NEMOTRON ANSWER ---\n"
    )

    print(answer)