import streamlit as st

from src.chat.manager import ChatManager
from src.ui.components import render_document_card


def render_sidebar(
    chat_manager: ChatManager,
    document_name: str | None,
    document_info: dict | None,
) -> None:
    """
    Render the NeMoDoc sidebar.
    """

    with st.sidebar:

        # ====================================================
        # BRAND
        # ====================================================

        st.title("📄 NeMoDoc")

        st.caption(
            "Document Intelligence"
        )

        st.divider()

        # ====================================================
        # NEW CHAT
        # ====================================================

        if st.button(
            "➕ New Chat",
            use_container_width=True,
        ):

            chat_manager.create_chat()

            st.rerun()

        # ====================================================
        # CHAT HISTORY
        # ====================================================

        st.markdown("### 💬 Chats")

        chats = chat_manager.list_chats()

        if not chats:

            st.caption(
                "No conversations yet."
            )

        else:

            for chat in chats:

                is_active = (
                    chat.chat_id
                    == chat_manager.active_chat_id
                )

                title = chat.title

                if (
                    title == "New Chat"
                    and chat.messages
                ):

                    first_user_message = next(
                        (
                            message
                            for message
                            in chat.messages
                            if message.role == "user"
                        ),
                        None,
                    )

                    if first_user_message:

                        title = (
                            first_user_message.content[:32]
                        )

                        if len(
                            first_user_message.content
                        ) > 32:

                            title += "..."

                if is_active:

                    button_label = (
                        f"● {title}"
                    )

                else:

                    button_label = (
                        f"  {title}"
                    )

                if st.button(
                    button_label,
                    key=f"chat_{chat.chat_id}",
                    use_container_width=True,
                ):

                    chat_manager.switch_chat(
                        chat.chat_id
                    )

                    st.rerun()

        st.divider()

        # ====================================================
        # DOCUMENT
        # ====================================================

        render_document_card(
            document_name=document_name,
            document_info=document_info,
        )

        st.divider()

        # ====================================================
        # CHAT ACTIONS
        # ====================================================

        active_chat = (
            chat_manager.get_active_chat()
        )

        if active_chat is not None:

            if active_chat.messages:

                if st.button(
                    "🗑️ Clear Chat",
                    use_container_width=True,
                ):

                    chat_manager.clear_active_chat()

                    st.rerun()

                if st.button(
                    "🗑️ Delete Chat",
                    use_container_width=True,
                ):

                    chat_manager.delete_chat(
                        active_chat.chat_id
                    )

                    st.rerun()

        # ====================================================
        # FOOTER
        # ====================================================

        st.divider()

        st.caption(
            "NeMoDoc v0.4"
        )

        st.caption(
            "RAG • NVIDIA Nemotron"
        )