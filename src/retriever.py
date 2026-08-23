from pathlib import Path

from .document_processor import (
    extract_text_from_pdf,
    chunk_text,
)

from .embeddings import EmbeddingModel

from .vector_store import VectorStore


class Retriever:
    """
    Handles document loading, chunking, embedding,
    vector storage, and similarity-based retrieval.
    """

    def __init__(self):
        """
        Initialize the embedding model and vector store.
        """

        print("Initializing Retriever...")

        # ---------------------------------------------------------
        # 1. Load embedding model
        # ---------------------------------------------------------

        self.embedding_model = EmbeddingModel()

        # ---------------------------------------------------------
        # 2. Vector store
        #
        # The embedding model currently produces
        # 384-dimensional vectors.
        # ---------------------------------------------------------

        self.vector_store = VectorStore(
            dimension=384
        )

        # Keep track of document information
        self.document_text = ""
        self.chunks = []

    def load_document(self, file_path: str):
        """
        Load a PDF document, extract its text,
        split it into chunks, generate embeddings,
        and store the vectors in FAISS.

        Args:
            file_path: Path to the PDF document.

        Returns:
            Dictionary containing document statistics.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Document not found: {file_path}"
            )

        print(f"\nReading PDF: {file_path}")

        # ---------------------------------------------------------
        # 1. Extract text
        # ---------------------------------------------------------

        self.document_text = extract_text_from_pdf(
            file_path
        )

        print(
            f"Extracted characters: "
            f"{len(self.document_text)}"
        )

        # ---------------------------------------------------------
        # 2. Split document into chunks
        # ---------------------------------------------------------

        self.chunks = chunk_text(
            self.document_text
        )

        print(
            f"Total chunks: "
            f"{len(self.chunks)}"
        )

        if not self.chunks:
            raise ValueError(
                "No text chunks were created from the document."
            )

        # ---------------------------------------------------------
        # 3. Generate embeddings
        # ---------------------------------------------------------

        print("\nGenerating embeddings...")

        embeddings = self.embedding_model.encode(
            self.chunks
        )

        print(
            f"Embedding shape: "
            f"{embeddings.shape}"
        )

        # ---------------------------------------------------------
        # 4. Store embeddings in FAISS
        # ---------------------------------------------------------

        self.vector_store.add(
            embeddings,
            self.chunks
        )

        print(
            f"\nVectors stored: "
            f"{len(self.vector_store)}"
        )

        return {
            "characters": len(self.document_text),
            "chunks": len(self.chunks),
            "vectors": len(self.vector_store),
        }

    def retrieve(
        self,
        query: str,
        top_k: int = 3
    ):
        """
        Retrieve the most relevant document chunks
        for a given question.

        Args:
            query: User's question.
            top_k: Number of chunks to retrieve.

        Returns:
            List of relevant chunks with similarity scores.
        """

        if not query.strip():
            return []

        if len(self.vector_store) == 0:
            return []

        # ---------------------------------------------------------
        # 1. Convert query into an embedding
        # ---------------------------------------------------------

        query_embedding = self.embedding_model.encode(
            [query]
        )

        # ---------------------------------------------------------
        # 2. Search FAISS
        # ---------------------------------------------------------

        results = self.vector_store.search(
            query_embedding[0],
            top_k=top_k
        )

        return results


if __name__ == "__main__":

    # ---------------------------------------------------------
    # Standalone test
    # ---------------------------------------------------------

    PDF_PATH = "data/uploads/test.pdf"

    retriever = Retriever()

    document_info = retriever.load_document(
        PDF_PATH
    )

    print("\nDocument loaded successfully.")

    print(
        f"Characters: "
        f"{document_info['characters']}"
    )

    print(
        f"Chunks: "
        f"{document_info['chunks']}"
    )

    # ---------------------------------------------------------
    # Test query
    # ---------------------------------------------------------

    query = "What is this course about?"

    print(f"\nQuery: {query}")

    results = retriever.retrieve(
        query,
        top_k=3
    )

    print("\nRetrieved chunks:")

    for index, result in enumerate(
        results,
        start=1
    ):

        print(
            f"\n--- Result {index} ---"
        )

        print(
            f"Similarity: "
            f"{result['score']:.4f}"
        )

        print(
            f"Text: "
            f"{result['chunk']}"
        )