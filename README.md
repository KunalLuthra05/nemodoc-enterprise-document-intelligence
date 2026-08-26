# NeMoDoc — Enterprise Document Intelligence System

> **An NVIDIA Nemotron-powered Enterprise Document Intelligence System using Retrieval-Augmented Generation (RAG) for intelligent document question answering, document analysis, and multi-document interaction.**

![Project Status](https://img.shields.io/badge/Status-v0.6%20Released-brightgreen)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![LLM](https://img.shields.io/badge/LLM-NVIDIA%20Nemotron-green)
![RAG](https://img.shields.io/badge/Architecture-RAG-purple)
![Vector Store](https://img.shields.io/badge/Vector%20Store-FAISS-orange)
![Interface](https://img.shields.io/badge/Interface-Streamlit-red)

---

## 📌 About the Project

**NeMoDoc** is an Enterprise Document Intelligence System designed to help users interact with and extract useful information from documents using natural language.

The system combines **Large Language Models (LLMs)** with **Retrieval-Augmented Generation (RAG)** to provide grounded answers based on uploaded documents rather than relying only on the model's internal knowledge.

The project is being developed as a capstone project for the course:

> **Introduction to LLM Applications and Prompt Design**

The course focuses on practical development of LLM-powered applications, including Prompt Engineering, Retrieval-Augmented Generation (RAG), LLM orchestration, document intelligence, GenAI Software Development Lifecycle (GenAI SDLC), and LLMOps.

NeMoDoc is being developed incrementally through five major releases:

    v0.2 → v0.4 → v0.6 → v0.8 → v1.0

Each version introduces a defined set of capabilities while maintaining a functional system.

---

# 🎯 Problem Statement

Organizations and individuals often work with large numbers of documents such as:

- Policies
- Contracts
- Reports
- Handbooks
- Guidelines
- Technical documents
- Organizational documentation

Finding specific information manually can be time-consuming, especially when documents are large or when information needs to be compared across multiple documents.

Traditional keyword search also struggles with understanding the meaning and context of natural-language questions.

NeMoDoc aims to solve this problem by allowing users to upload documents and interact with them using natural language.

---

# 💡 Project Objective

The primary objective of NeMoDoc is to build an LLM-powered document intelligence system capable of:

- Processing uploaded documents
- Extracting and indexing document content
- Retrieving relevant information using RAG
- Answering questions using retrieved document context
- Maintaining conversational context
- Managing multiple document-backed conversations
- Comparing information across documents
- Providing grounded and traceable responses

The system uses **one primary LLM — NVIDIA Nemotron**.

No multi-agent architecture is planned for this project.

---

# 🧠 Core Architecture

The fundamental architecture of NeMoDoc is:

    User
      │
      ▼
    Document Upload
      │
      ▼
    Text Extraction
      │
      ▼
    Chunking
      │
      ▼
    Embeddings
      │
      ▼
    FAISS Vector Store
      │
      ▼
    RAG Retrieval
      │
      ▼
    Retrieved Document Context + User Prompt
      │
      ▼
    NVIDIA Nemotron
      │
      ▼
    Response

The LLM is responsible for understanding retrieved context and generating the final response.

The RAG pipeline is responsible for finding relevant information from the user's documents.

---

# 🔍 Retrieval-Augmented Generation (RAG)

RAG is a core component of NeMoDoc.

Instead of sending an entire document directly to the LLM, the system:

1. Extracts text from uploaded documents.
2. Divides the text into manageable chunks.
3. Converts chunks into vector representations.
4. Stores the vectors in FAISS.
5. Converts the user's question into a vector representation.
6. Retrieves the most relevant document chunks.
7. Provides the retrieved context to NVIDIA Nemotron.
8. Generates an answer based on the retrieved information.

Conceptually:

    Documents
        │
        ▼
    Text Extraction
        │
        ▼
    Chunking
        │
        ▼
    Embeddings
        │
        ▼
    FAISS Vector Store
        │
        ├───────────────┐
        │               │
        ▼               ▼
    User Question   Query Embedding
                        │
                        ▼
                Similarity Search
                        │
                        ▼
                Relevant Context
                        │
                        ▼
                 NVIDIA Nemotron
                        │
                        ▼
                      Answer

---

# 🤖 NVIDIA Nemotron

NeMoDoc uses **NVIDIA Nemotron** as its primary LLM.

The project intentionally uses a **single LLM architecture** rather than combining multiple language models or creating a multi-agent system.

The same Nemotron-powered system can support different capabilities through appropriate prompts, retrieved context, and application workflows.

Current and planned capabilities include:

- Document question answering
- Conversational document interaction
- Document summarization
- Document analysis
- Information extraction
- Cross-document reasoning
- Executive summary generation

---

# 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM | NVIDIA Nemotron |
| Architecture | Retrieval-Augmented Generation |
| Embeddings | Sentence-transformer embedding model |
| Vector Store | FAISS |
| Interface | Streamlit |
| Version Control | Git + GitHub |
| Document Format | PDF |

---

# 🚀 Development Roadmap

NeMoDoc is being developed through five major versions.

---

## v0.2 — Core RAG Prototype

**Goal:** Build the first working document question-answering pipeline.

### Implemented features

- PDF upload
- PDF text extraction
- Text cleaning
- Document chunking
- Embeddings
- FAISS vector storage
- Similarity retrieval
- NVIDIA Nemotron API integration
- Prompt-based question answering
- Initial Streamlit interface

### Workflow

    PDF
     ↓
    Text Extraction
     ↓
    Chunking
     ↓
    Embeddings
     ↓
    FAISS Vector Store
     ↓
    User Question
     ↓
    Relevant Context Retrieval
     ↓
    NVIDIA Nemotron
     ↓
    Answer

### v0.2 Success Criterion

A user can upload a PDF and ask a question whose answer is generated using information retrieved from that document.

---

## v0.4 — Conversational Document Interface

**Goal:** Transform the basic RAG pipeline into an interactive conversational document assistant.**

### Implemented features

- Conversational chat
- Conversation history
- Document-aware conversations
- Multiple chats
- Chat switching
- Clear chat history
- Delete conversations
- Retrieved document source inspection
- Redesigned Streamlit interface
- Modular chat architecture
- Improved user interface

### Architecture

v0.4 introduced dedicated chat and UI modules:

    src/
    │
    ├── chat/
    │   ├── history.py
    │   ├── manager.py
    │   └── models.py
    │
    ├── ui/
    │   ├── chat.py
    │   ├── components.py
    │   ├── sidebar.py
    │   └── styles.py
    │
    ├── retriever.py
    ├── vector_store.py
    ├── embeddings.py
    └── llm.py

---

## v0.6 — Multi-Document Chat Architecture

**Goal:** Introduce independent document-backed conversations and separate document management from chat management.

### Implemented features

- Independent documents per conversation
- Multiple isolated conversations
- Chat/document isolation
- Stable SHA-256 document identification
- Dedicated `DocumentManager`
- Dedicated document metadata model
- Independent retriever instances
- Persistent FAISS vector-store architecture
- Reuse of previously processed documents
- Loading of persisted vector stores
- Document-aware conversation retrieval
- Separation of document and conversation lifecycle

### Architecture Improvement

In v0.4, multiple conversations existed, but document state was primarily managed at the application level.

v0.6 separates conversation management from document management:

    NeMoDoc
       │
       ├───────────────────────┐
       │                       │
    ChatManager          DocumentManager
       │                       │
       ├───────────┐           ├───────────────┐
       │           │           │               │
    Chat #1     Chat #2   Document #1      Document #2
       │           │           │               │
     PDF #1      PDF #2    Retriever #1     Retriever #2

Each conversation can therefore be associated with its own document without leaking document state between chats.

### Document Identification

Documents are identified using a SHA-256 hash derived from their file contents:

    PDF
     │
     ▼
    SHA-256
     │
     ▼
    Stable Document ID
     │
     ├── Document Metadata
     ├── Retriever
     └── Persistent FAISS Store

This allows the system to recognize previously processed documents.

### v0.6 Validation

The following functionality has been tested:

- [x] Multiple conversations
- [x] Independent PDF per conversation
- [x] Conversation history isolation
- [x] Correct document retrieval after switching chats
- [x] Stable document identification
- [x] Independent document-backed retrieval
- [x] Persistent vector-store architecture
- [x] Existing vector-store loading
- [x] Multi-document chat workflow

---

## v0.8 — Multi-Document Intelligence

**Goal:** Extend NeMoDoc from independent document-backed conversations toward true document collection intelligence.**

### Planned features

- Multiple PDF uploads within a document collection
- Document collection management
- Multi-document RAG
- Cross-document question answering
- Document comparison
- Similarity and difference detection
- Cross-document analysis
- Improved document management
- Advanced retrieval strategies

### Example

    Document A ──┐
                 │
    Document B ──┼──► Multi-Document RAG ──► Nemotron
                 │
    Document C ──┘

---

## v1.0 — Complete Enterprise Document Intelligence System

**Goal:** Produce the final polished version of NeMoDoc.**

### Planned capabilities

- Complete document ingestion pipeline
- Advanced RAG
- Source citations
- Hallucination controls
- Document summarization
- Structured document analysis
- Multi-document RAG
- Cross-document question answering
- Document comparison
- Document management
- Polished user interface
- Performance and reliability improvements
- Testing and evaluation
- Executive summary generation

The final release will also include comprehensive project documentation and evaluation results.

---

# 📊 Evaluation

The system will be evaluated throughout development rather than only at the final release.

Potential evaluation areas include:

### Retrieval

- Relevance of retrieved chunks
- Retrieval accuracy
- Top-K retrieval performance

### Generation

- Answer correctness
- Groundedness
- Context relevance
- Hallucination rate

### System Performance

- Document processing time
- Retrieval latency
- LLM response time

### User Experience

- Ease of document upload
- Question-answering usability
- Response clarity
- Source traceability

The final project will include testing across different document types and question types.

---

# 📁 Project Structure

The current project structure is:

    NeMoDoc/
    │
    ├── README.md
    ├── requirements.txt
    ├── .gitignore
    │
    ├── app.py
    │
    ├── src/
    │   ├── __init__.py
    │   ├── document_processor.py
    │   ├── embeddings.py
    │   ├── llm.py
    │   ├── prompts.py
    │   ├── retriever.py
    │   └── vector_store.py
    │
    │   ├── chat/
    │   │   ├── __init__.py
    │   │   ├── history.py
    │   │   ├── manager.py
    │   │   └── models.py
    │   │
    │   ├── documents/
    │   │   ├── __init__.py
    │   │   ├── manager.py
    │   │   └── models.py
    │   │
    │   └── ui/
    │       ├── __init__.py
    │       ├── chat.py
    │       ├── components.py
    │       ├── sidebar.py
    │       └── styles.py
    │
    ├── data/
    │   ├── uploads/
    │   └── documents/
    │
    └── tests/

---

# 🔐 Security & API Keys

API credentials will **never be committed to the repository**.

Environment variables are used for sensitive configuration.

Example:

    NVIDIA_API_KEY=your_api_key_here

The actual API key should remain in the local `.env` file and be excluded using `.gitignore`.

---

# 📚 Course Context

NeMoDoc is being developed as a capstone project for the course:

**Introduction to LLM Applications and Prompt Design**

The course covers:

- Large Language Models
- Prompt Engineering
- Retrieval-Augmented Generation
- Embeddings
- Vector Databases
- LLM Orchestration
- AI Agents
- GenAI SDLC
- LLMOps
- Responsible AI
- Enterprise GenAI applications

The course includes a dedicated capstone development phase covering implementation, feature enhancement, testing, evaluation, project review, demonstration, and feedback.

---

# 📋 Project Assignment

NeMoDoc is based on the **Enterprise Document Intelligence System** project specification.

The project specification describes a system for organizations dealing with large numbers of documents such as:

- Policies
- Contracts
- Reports

The required capabilities include:

- Document upload
- RAG-based question answering
- Prompt-engineered document summarization
- Document analysis

Automatic executive-summary generation is identified as a bonus capability.

---

# 🏗️ Development Philosophy

NeMoDoc is being developed incrementally.

Instead of attempting to implement every feature immediately, each release introduces a specific set of capabilities while maintaining a functional application.

    v0.2
      │
      ├── Core RAG
      │
      ▼
    v0.4
      │
      ├── Conversational Document Interface
      │
      ▼
    v0.6
      │
      ├── Multi-Document Chat Architecture
      │
      ▼
    v0.8
      │
      ├── Multi-Document Intelligence
      │
      ▼
    v1.0
      │
      └── Complete Enterprise System

This approach allows every major milestone to be tested, documented, and demonstrated independently.

---

# 📈 Current Status

## Version: `v0.6 — Released` 🚀

NeMoDoc v0.6 has been successfully implemented and tested.

### Completed

- [x] Project initialization
- [x] GitHub repository
- [x] Project documentation
- [x] NVIDIA Nemotron integration
- [x] PDF processing
- [x] Text extraction
- [x] Text chunking
- [x] Embeddings
- [x] FAISS vector storage
- [x] RAG retrieval
- [x] Document question answering
- [x] Conversational chat
- [x] Conversation history
- [x] Multiple conversations
- [x] Chat switching
- [x] Clear chat history
- [x] Delete conversations
- [x] Retrieved source inspection
- [x] Chat/document isolation
- [x] Independent documents per conversation
- [x] Document management architecture
- [x] Stable document identification
- [x] Persistent document vector-store architecture
- [x] Independent document-backed retrieval
- [x] v0.6 testing

### Current Milestone

**v0.6 — Multi-Document Chat Architecture**

The core architecture for independent document-backed conversations is complete.

### Next Milestone

**v0.8 — Multi-Document Intelligence**

---

# 🎯 Final Goal

The final goal of NeMoDoc is to create a practical, LLM-powered document intelligence platform that demonstrates how:

**NVIDIA Nemotron + Retrieval-Augmented Generation + Prompt Engineering + Document Processing**

can be combined to build a useful enterprise-oriented GenAI application.

The project will progress from a basic document Q&A prototype to a complete multi-document intelligence system through controlled version releases.

---

# 👨‍💻 Project

**Project:** NeMoDoc  
**Type:** Enterprise Document Intelligence System  
**LLM:** NVIDIA Nemotron  
**Architecture:** Retrieval-Augmented Generation (RAG)  
**Vector Store:** FAISS  
**Interface:** Streamlit  
**Current Version:** `v0.6`  
**Development:** `v0.2 → v0.4 → v0.6 → v0.8 → v1.0`

---

> **Built as a practical exploration of LLM applications, RAG, prompt engineering, and GenAI software development.**