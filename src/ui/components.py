import streamlit as st


def render_document_card(
    document_name: str | None,
    document_info: dict | None,
) -> None:
    """
    Render the currently loaded document.
    """

    st.markdown("### 📄 Current Document")

    if not document_name:

        st.caption(
            "No document uploaded."
        )

        return

    st.markdown(
        f"**{document_name}**"
    )

    if document_info:

        col1, col2 = st.columns(2)

        with col1:

            st.caption("Characters")

            st.write(
                f"{document_info['characters']:,}"
            )

        with col2:

            st.caption("Chunks")

            st.write(
                str(document_info["chunks"])
            )


def render_empty_state() -> None:
    """
    Render the initial NeMoDoc welcome screen.
    """

    st.write("")

    st.markdown(
        "# 📄 NeMoDoc"
    )

    st.markdown(
        "### Document Intelligence"
    )

    st.write(
        "Upload a PDF and start a conversation "
        "with your document."
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info(
            "**📚 Understand**\n\n"
            "Ask questions about your documents."
        )

    with col2:

        st.info(
            "**🔎 Retrieve**\n\n"
            "Find the most relevant information."
        )

    with col3:

        st.info(
            "**🤖 Ask Nemotron**\n\n"
            "Get grounded answers using NVIDIA Nemotron."
        )


def render_message_sources(
    sources: list[dict],
) -> None:
    """
    Render retrieved document chunks.
    """

    if not sources:
        return

    with st.expander(
        "🔎 View retrieved document sources"
    ):

        for index, result in enumerate(
            sources,
            start=1,
        ):

            st.markdown(
                f"**Source {index}**"
            )

            st.caption(
                f"Similarity score: "
                f"{result['score']:.4f}"
            )

            st.write(
                result["chunk"]
            )

            if index < len(sources):

                st.divider()


def render_message(
    role: str,
    content: str,
    sources: list[dict] | None = None,
) -> None:
    """
    Render a single conversation message.
    """

    with st.chat_message(role):

        st.markdown(content)

        if (
            role == "assistant"
            and sources
        ):

            render_message_sources(
                sources
            )


def render_document_status(
    document_name: str | None,
) -> None:
    """
    Render a compact document status indicator.
    """

    if document_name:

        st.caption(
            f"📄 {document_name}"
        )

    else:

        st.caption(
            "📄 No document loaded"
        )