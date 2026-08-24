def apply_neomodoc_styles() -> None:
    """
    Apply the global NeMoDoc UI styling.

    The styling is kept in one place so the visual design
    can be changed without touching the application logic.
    """

    import streamlit as st

    st.markdown(
        """
        <style>

        /* =====================================================
           GLOBAL
           ===================================================== */

        .stApp {
            background-color: #0b0f14;
        }

        .main {
            background-color: #0b0f14;
        }

        [data-testid="stAppViewContainer"] {
            background-color: #0b0f14;
        }

        [data-testid="stHeader"] {
            background-color: transparent;
        }


        /* =====================================================
           SIDEBAR
           ===================================================== */

        [data-testid="stSidebar"] {
            background-color: #11161d;
            border-right: 1px solid #252c36;
        }

        [data-testid="stSidebar"] > div:first-child {
            padding-top: 1.5rem;
        }


        /* =====================================================
           SIDEBAR BUTTONS
           ===================================================== */

        [data-testid="stSidebar"] .stButton > button {
            width: 100%;
            border-radius: 8px;
            border: 1px solid #2a323d;
            background-color: #171d25;
            color: #e7edf5;
            transition: all 0.15s ease;
        }

        [data-testid="stSidebar"] .stButton > button:hover {
            border-color: #4b5563;
            background-color: #1c2430;
        }


        /* =====================================================
           MAIN CONTENT
           ===================================================== */

        .block-container {
            max-width: 1100px;
            padding-top: 2rem;
            padding-bottom: 7rem;
        }


        /* =====================================================
           HEADINGS
           ===================================================== */

        h1 {
            letter-spacing: -0.03em;
            font-weight: 700;
        }

        h2 {
            letter-spacing: -0.02em;
        }

        h3 {
            letter-spacing: -0.015em;
        }


        /* =====================================================
           CHAT MESSAGES
           ===================================================== */

        [data-testid="stChatMessage"] {
            padding-top: 1rem;
            padding-bottom: 1rem;
        }

        [data-testid="stChatMessageContent"] {
            max-width: 850px;
        }


        /* =====================================================
           CHAT INPUT
           ===================================================== */

        [data-testid="stChatInput"] {
            border-top: 1px solid #252c36;
            padding-top: 1rem;
        }

        [data-testid="stChatInput"] textarea {
            background-color: #171d25;
            border: 1px solid #303946;
            border-radius: 14px;
            color: #edf2f7;
        }

        [data-testid="stChatInput"] textarea:focus {
            border-color: #596579;
            box-shadow: none;
        }


        /* =====================================================
           FILE UPLOADER
           ===================================================== */

        [data-testid="stFileUploader"] {
            background-color: #11161d;
            border-radius: 12px;
            border: 1px solid #252c36;
            padding: 0.5rem;
        }


        /* =====================================================
           METRICS
           ===================================================== */

        [data-testid="stMetric"] {
            background-color: #11161d;
            border: 1px solid #252c36;
            border-radius: 10px;
            padding: 1rem;
        }


        /* =====================================================
           EXPANDERS
           ===================================================== */

        [data-testid="stExpander"] {
            background-color: #11161d;
            border: 1px solid #252c36;
            border-radius: 10px;
        }


        /* =====================================================
           DIVIDERS
           ===================================================== */

        hr {
            border-color: #252c36;
        }


        /* =====================================================
           CAPTIONS
           ===================================================== */

        .stCaption {
            color: #8c98a8;
        }


        /* =====================================================
           SUCCESS / WARNING / ERROR
           ===================================================== */

        [data-testid="stAlert"] {
            border-radius: 10px;
        }


        /* =====================================================
           SCROLLBAR
           ===================================================== */

        ::-webkit-scrollbar {
            width: 8px;
        }

        ::-webkit-scrollbar-track {
            background: #0b0f14;
        }

        ::-webkit-scrollbar-thumb {
            background: #303946;
            border-radius: 10px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: #465160;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )