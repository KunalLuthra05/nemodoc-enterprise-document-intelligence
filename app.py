from pathlib import Path
import hashlib

import streamlit as st

from src.retriever import Retriever
from src.llm import ask_nemotron

from src.chat.manager import ChatManager

from src.ui.styles import apply_neomodoc_styles
from src.ui.sidebar import render_sidebar
from src.ui.chat import (
    render_chat_history,
    render_chat_input,
)
from src.ui.components import (
    render_empty_state,
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NeMoDoc",
    page_icon="📄",
    layout="wide",
)


# ============================================================
# GLOBAL STYLING
# ============================================================

apply_neomodoc_styles()


# ============================================================
# SESSION STATE
# ============================================================

if "chat_manager" not in st.session_state:
    st.session_state.chat_manager = ChatManager()


# ------------------------------------------------------------
# DOCUMENT REGISTRY
#
# Stores processed documents independently from chats.
#
# document_id
#     ↓
# {
#     "retriever": Retriever,
#     "name": filename,
#     "info": document_info
# }
#
# This allows different chats to use different documents.
# ------------------------------------------------------------

if "document_registry" not in st.session_state:
    st.session_state.document_registry = {}


# ============================================================
# CHAT INITIALIZATION
# ============================================================

chat_manager = st.session_state.chat_manager

chat_manager.ensure_chat()

active_chat = chat_manager.get_active_chat()


# ============================================================
# CURRENT DOCUMENT
# ============================================================

current_document_id = None
current_retriever = None
current_document_name = None
current_document_info = None


if active_chat is not None and active_chat.document_ids:

    # --------------------------------------------------------
    # v0.4 supports one document per chat.
    #
    # v0.6 can extend this to multiple documents.
    # --------------------------------------------------------

    current_document_id = active_chat.document_ids[0]

    document = (
        st.session_state.document_registry.get(
            current_document_id
        )
    )

    if document is not None:

        current_retriever = document["retriever"]

        current_document_name = document["name"]

        current_document_info = document["info"]


# ============================================================
# SIDEBAR
# ============================================================

render_sidebar(
    chat_manager=chat_manager,
    document_name=current_document_name,
    document_info=current_document_info,
)


# ============================================================
# MAIN HEADER
# ============================================================

st.title("💬 NeMoDoc")

st.caption(
    "Conversational Document Intelligence powered by "
    "Retrieval-Augmented Generation and NVIDIA Nemotron."
)


# ============================================================
# DOCUMENT SECTION
# ============================================================

st.subheader("📄 Document")


if current_document_name:

    st.success(
        f"Current document: **{current_document_name}**"
    )

else:

    st.caption(
        "No document is attached to this chat."
    )


# ============================================================
# PDF UPLOAD
# ============================================================

uploaded_file = st.file_uploader(
    "Upload a PDF document",
    type=["pdf"],
    key=f"pdf_uploader_{active_chat.chat_id}",
    help=(
        "Upload a PDF to attach it to this conversation."
    ),
)


# ============================================================
# PROCESS DOCUMENT
# ============================================================

if uploaded_file is not None:

    file_bytes = uploaded_file.getvalue()

    # --------------------------------------------------------
    # Generate a stable ID from the actual file contents.
    # --------------------------------------------------------

    document_id = hashlib.sha256(
        file_bytes
    ).hexdigest()


    # --------------------------------------------------------
    # Determine whether this document is already attached
    # to the current chat.
    # --------------------------------------------------------

    document_already_attached = (
        document_id in active_chat.document_ids
    )


    # --------------------------------------------------------
    # PROCESS ONLY IF DOCUMENT HAS NEVER BEEN PROCESSED.
    # --------------------------------------------------------

    if (
        document_id
        not in st.session_state.document_registry
    ):

        upload_directory = Path(
            "data/uploads"
        )

        upload_directory.mkdir(
            parents=True,
            exist_ok=True,
        )


        pdf_path = (
            upload_directory
            / uploaded_file.name
        )


        # ----------------------------------------------------
        # Save uploaded PDF.
        # ----------------------------------------------------

        with open(
            pdf_path,
            "wb",
        ) as file:

            file.write(file_bytes)


        try:

            with st.spinner(
                "Processing document..."
            ):

                retriever = Retriever()

                document_info = (
                    retriever.load_document(
                        str(pdf_path)
                    )
                )


            # ------------------------------------------------
            # Store processed document.
            # ------------------------------------------------

            st.session_state.document_registry[
                document_id
            ] = {
                "retriever": retriever,
                "name": uploaded_file.name,
                "info": document_info,
            }


        except Exception as error:

            st.error(
                f"Failed to process the document: "
                f"{error}"
            )

            st.stop()


    # ========================================================
    # ATTACH DOCUMENT TO CURRENT CHAT
    # ========================================================

    if not document_already_attached:

        # ----------------------------------------------------
        # v0.4:
        # One document per chat.
        #
        # If another document was attached previously,
        # replace it.
        # ----------------------------------------------------

        active_chat.document_ids = [
            document_id
        ]


        # ----------------------------------------------------
        # A new document means a new conversation context.
        # ----------------------------------------------------

        active_chat.clear_messages()


        # ----------------------------------------------------
        # Get processed document.
        # ----------------------------------------------------

        document = (
            st.session_state.document_registry[
                document_id
            ]
        )


        current_document_id = document_id

        current_retriever = document["retriever"]

        current_document_name = document["name"]

        current_document_info = document["info"]


        # ----------------------------------------------------
        # IMPORTANT:
        #
        # Rerun ONLY when the document was newly attached.
        #
        # This prevents the infinite rerun loop.
        # ----------------------------------------------------

        st.rerun()


    # ========================================================
    # DOCUMENT ALREADY ATTACHED
    # ========================================================

    else:

        document = (
            st.session_state.document_registry.get(
                document_id
            )
        )


        if document is not None:

            current_document_id = document_id

            current_retriever = document["retriever"]

            current_document_name = document["name"]

            current_document_info = document["info"]


# ============================================================
# MAIN DOCUMENT STATE
# ============================================================

if current_retriever is None:

    render_empty_state()


else:

    # ========================================================
    # CURRENT CHAT
    # ========================================================

    active_chat = (
        chat_manager.get_active_chat()
    )


    if active_chat is None:

        active_chat = (
            chat_manager.create_chat()
        )


    # ========================================================
    # CHAT TITLE
    # ========================================================

    if (
        active_chat.title == "New Chat"
        and active_chat.messages
    ):

        first_user_message = next(
            (
                message
                for message in active_chat.messages
                if message.role == "user"
            ),
            None,
        )


        if first_user_message:

            title = (
                first_user_message.content
            )


            if len(title) > 40:

                title = (
                    title[:40]
                    + "..."
                )


            active_chat.title = title


    # ========================================================
    # CHAT HEADER
    # ========================================================

    st.divider()

    st.subheader(
        active_chat.title
    )


    # ========================================================
    # CHAT HISTORY
    # ========================================================

    render_chat_history(
        chat_manager
    )


    # ========================================================
    # CHAT INPUT
    # ========================================================

    render_chat_input(
        chat_manager=chat_manager,
        retriever=current_retriever,
        ask_nemotron=ask_nemotron,
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "NeMoDoc v0.4 • Conversational Document Intelligence"
)