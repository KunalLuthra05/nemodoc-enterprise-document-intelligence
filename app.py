from pathlib import Path
import hashlib

import streamlit as st

from src.retriever import Retriever
from src.llm import ask_nemotron


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NeMoDoc",
    page_icon="📄",
    layout="wide",
)


# ============================================================
# SESSION STATE
# ============================================================

if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None

if "document_info" not in st.session_state:
    st.session_state.document_info = None


# ============================================================
# HEADER
# ============================================================

st.title("📄 NeMoDoc")

st.caption(
    "Enterprise Document Intelligence powered by "
    "Retrieval-Augmented Generation and NVIDIA Nemotron"
)

st.divider()


# ============================================================
# PDF UPLOAD
# ============================================================

st.subheader("📄 Upload a document")

uploaded_file = st.file_uploader(
    "Upload a PDF document",
    type=["pdf"],
    help="Upload a PDF to create a searchable knowledge base.",
)


# ============================================================
# PROCESS DOCUMENT
# ============================================================

if uploaded_file is not None:

    file_bytes = uploaded_file.getvalue()

    # Create a unique ID based on the actual file contents.
    document_id = hashlib.sha256(
        file_bytes
    ).hexdigest()

    # Only process when the uploaded document changes.
    if st.session_state.document_id != document_id:

        upload_directory = Path("data/uploads")

        upload_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        pdf_path = (
            upload_directory /
            uploaded_file.name
        )

        # Save uploaded PDF.
        with open(pdf_path, "wb") as file:
            file.write(file_bytes)

        try:

            with st.spinner(
                "Processing document..."
            ):

                # Create a fresh retriever for the new document.
                retriever = Retriever()

                # Process:
                # PDF → text → chunks → embeddings → FAISS
                document_info = retriever.load_document(
                    str(pdf_path)
                )

                # Store the processed document in session.
                st.session_state.retriever = retriever

                st.session_state.document_id = document_id

                st.session_state.document_name = (
                    uploaded_file.name
                )

                st.session_state.document_info = (
                    document_info
                )

            st.success(
                f"Successfully processed "
                f"'{uploaded_file.name}'."
            )

        except Exception as error:

            st.error(
                f"Failed to process the document: {error}"
            )

            # Reset session state if processing failed.
            st.session_state.retriever = None
            st.session_state.document_id = None
            st.session_state.document_name = None
            st.session_state.document_info = None


# ============================================================
# DOCUMENT INFORMATION
# ============================================================

if (
    st.session_state.retriever is not None
    and st.session_state.document_info is not None
):

    document_info = st.session_state.document_info

    st.subheader("📊 Document Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Document",
            st.session_state.document_name
        )

    with col2:

        st.metric(
            "Characters",
            document_info["characters"]
        )

    with col3:

        st.metric(
            "Chunks",
            document_info["chunks"]
        )

    st.divider()


# ============================================================
# QUESTION & ANSWER
# ============================================================

if st.session_state.retriever is not None:

    st.subheader("💬 Ask a question")

    question = st.text_input(
        "Your question",
        placeholder="Example: What is this document about?",
    )

    if st.button(
        "🤖 Ask NeMoDoc",
        type="primary"
    ):

        if not question.strip():

            st.warning(
                "Please enter a question first."
            )

        else:

            retriever = st.session_state.retriever

            try:

                # --------------------------------------------
                # Retrieve relevant chunks
                # --------------------------------------------

                with st.spinner(
                    "Searching the document..."
                ):

                    results = retriever.retrieve(
                        question,
                        top_k=3
                    )

                if not results:

                    st.warning(
                        "I couldn't find relevant "
                        "information in the document."
                    )

                else:

                    # ----------------------------------------
                    # Build context
                    # ----------------------------------------

                    context_parts = []

                    for result in results:

                        context_parts.append(
                            result["chunk"]
                        )

                    context = "\n\n".join(
                        context_parts
                    )

                    # ----------------------------------------
                    # Ask Nemotron
                    # ----------------------------------------

                    with st.spinner(
                        "Generating answer with Nemotron..."
                    ):

                        answer = ask_nemotron(
                            question,
                            context
                        )

                    # ----------------------------------------
                    # Display answer
                    # ----------------------------------------

                    st.subheader(
                        "🤖 NeMoDoc Answer"
                    )

                    st.write(answer)

                    # ----------------------------------------
                    # Retrieved chunks
                    # ----------------------------------------

                    with st.expander(
                        "🔎 View retrieved document chunks"
                    ):

                        for index, result in enumerate(
                            results,
                            start=1
                        ):

                            st.markdown(
                                f"### Result {index}"
                            )

                            st.caption(
                                f"Similarity score: "
                                f"{result['score']:.4f}"
                            )

                            st.write(
                                result["chunk"]
                            )

                            if index < len(results):

                                st.divider()

            except Exception as error:

                st.error(
                    f"An error occurred: {error}"
                )


# ============================================================
# INITIAL STATE
# ============================================================

else:

    st.info(
        "👆 Upload a PDF above to start using NeMoDoc."
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "NeMoDoc v0.2 • Document Intelligence with RAG"
)