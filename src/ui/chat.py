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
    retrievers: dict[str, object],
    ask_nemotron,
) -> None:
    """
    Render the chat input and process new questions.

    Multiple retrievers can be supplied.

    Each retriever represents one document attached
    to the active chat.
    """

    question = st.chat_input(
        "Ask something about your documents..."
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
    # Display user message immediately.
    # --------------------------------------------------------

    with st.chat_message("user"):

        st.markdown(question)

    try:

        # ====================================================
        # DOCUMENT RETRIEVAL
        # ====================================================

        all_results = []

        if not retrievers:

            st.warning(
                "No documents are attached to this chat."
            )

            return

        with st.spinner(
            "Searching your documents..."
        ):

            for document_id, retriever in (
                retrievers.items()
            ):

                results = retriever.retrieve(
                    question,
                    top_k=3,
                )

                # --------------------------------------------
                # Attach document ID to each source.
                # --------------------------------------------

                for result in results:

                    result_with_document = {
                        **result,
                        "document_id": document_id,
                    }

                    all_results.append(
                        result_with_document
                    )

        # ====================================================
        # SORT RESULTS
        # ====================================================

        all_results.sort(
            key=lambda result: result["score"],
            reverse=True,
        )

        # Keep the strongest results across
        # all attached documents.

        all_results = all_results[:6]

        # ====================================================
        # BUILD CONTEXT
        # ====================================================

        context_parts = []

        for result in all_results:

            context_parts.append(
                result["chunk"]
            )

        context = "\n\n".join(
            context_parts
        )

        # ====================================================
        # CONVERSATION HISTORY
        # ====================================================

        chat_history = (
            history.get_llm_history()
        )

        # ====================================================
        # GENERATE ANSWER
        # ====================================================

        with st.spinner(
            "Thinking..."
        ):

            answer = ask_nemotron(
                question=question,
                context=context,
                chat_history=chat_history,
            )

        # ====================================================
        # SAVE USER MESSAGE
        # ====================================================

        history.add_user_message(
            question
        )

        # ====================================================
        # SAVE ASSISTANT MESSAGE
        # ====================================================

        history.add_assistant_message(
            content=answer,
            sources=all_results,
        )

        # ====================================================
        # DISPLAY ASSISTANT RESPONSE
        # ====================================================

        with st.chat_message(
            "assistant"
        ):

            st.markdown(answer)

            if all_results:

                render_message_sources(
                    all_results
                )

    except Exception as error:

        st.error(
            f"An error occurred: {error}"
        )