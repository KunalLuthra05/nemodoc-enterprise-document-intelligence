import streamlit as st

from src.chat.manager import ChatManager
from src.ui.components import (
    render_message,
    render_message_sources,
)


def render_chat_history(
    chat_manager: ChatManager,
) -> None:
    """
    Render all messages from the active chat.
    """

    chat = chat_manager.get_active_chat()

    if chat is None:
        return

    for message in chat.messages:

        render_message(
            role=message.role,
            content=message.content,
            sources=message.sources,
        )


def build_chat_history(
    chat_manager: ChatManager,
) -> list[dict]:
    """
    Convert the active chat into the message format
    expected by the LLM.
    """

    history = (
        chat_manager.get_active_history()
    )

    if history is None:
        return []

    return history.get_llm_history()


def render_chat_input(
    chat_manager: ChatManager,
    retriever,
    ask_nemotron,
) -> None:
    """
    Render the chat input and process new questions.

    The function handles:

    User question
        ↓
    Document retrieval
        ↓
    Conversation history
        ↓
    Nemotron
        ↓
    Save conversation
        ↓
    Display answer
    """

    question = st.chat_input(
        "Ask something about your document..."
    )

    if not question:
        return

    question = question.strip()

    if not question:
        return

    history = (
        chat_manager.get_active_history()
    )

    if history is None:
        st.error(
            "No active conversation is available."
        )

        return

    # --------------------------------------------------------
    # Display the user's message immediately.
    # --------------------------------------------------------

    with st.chat_message("user"):

        st.markdown(question)

    try:

        # ----------------------------------------------------
        # Retrieve relevant document chunks.
        # ----------------------------------------------------

        with st.spinner(
            "Searching the document..."
        ):

            results = retriever.retrieve(
                question,
                top_k=3,
            )

        # ----------------------------------------------------
        # Build document context.
        # ----------------------------------------------------

        context_parts = []

        for result in results:

            context_parts.append(
                result["chunk"]
            )

        context = "\n\n".join(
            context_parts
        )

        # ----------------------------------------------------
        # Get previous conversation.
        #
        # The current question is intentionally NOT included
        # here because ask_nemotron() adds it separately.
        # ----------------------------------------------------

        chat_history = (
            history.get_llm_history()
        )

        # ----------------------------------------------------
        # Generate answer.
        # ----------------------------------------------------

        with st.spinner(
            "Thinking..."
        ):

            answer = ask_nemotron(
                question=question,
                context=context,
                chat_history=chat_history,
            )

        # ----------------------------------------------------
        # Save user message.
        # ----------------------------------------------------

        history.add_user_message(
            question
        )

        # ----------------------------------------------------
        # Save assistant response.
        # ----------------------------------------------------

        history.add_assistant_message(
            content=answer,
            sources=results,
        )

        # ----------------------------------------------------
        # Display assistant response.
        # ----------------------------------------------------

        with st.chat_message(
            "assistant"
        ):

            st.markdown(answer)

            if results:

                render_message_sources(
                    results
                )

    except Exception as error:

        st.error(
            f"An error occurred: {error}"
        )