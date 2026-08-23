import faiss
import numpy as np


class VectorStore:
    """
    FAISS-based vector store for document chunk embeddings.
    """

    def __init__(self, dimension: int):
        """
        Initialize the FAISS index.

        Args:
            dimension: Size of each embedding vector.
        """

        self.dimension = dimension

        # Inner product works well with normalized embeddings.
        self.index = faiss.IndexFlatIP(dimension)

        # Store the original text chunks alongside vectors.
        self.chunks = []

    def add(self, embeddings, chunks: list[str]):
        """
        Add embeddings and their corresponding text chunks.

        Args:
            embeddings: Embedding vectors.
            chunks: Original document chunks.
        """

        if len(embeddings) != len(chunks):
            raise ValueError(
                "The number of embeddings must match "
                "the number of chunks."
            )

        if len(embeddings) == 0:
            return

        vectors = np.asarray(
            embeddings,
            dtype="float32"
        )

        self.index.add(vectors)

        self.chunks.extend(chunks)

    def search(
        self,
        query_embedding,
        top_k: int = 3
    ):
        """
        Search for the most relevant chunks.

        Args:
            query_embedding: Embedding vector for the query.
            top_k: Number of results to return.

        Returns:
            List of dictionaries containing chunks and similarity scores.
        """

        if self.index.ntotal == 0:
            return []

        query_vector = np.asarray(
            query_embedding,
            dtype="float32"
        )

        if query_vector.ndim == 1:
            query_vector = query_vector.reshape(1, -1)

        scores, indices = self.index.search(
            query_vector,
            min(top_k, self.index.ntotal)
        )

        results = []

        for score, index in zip(
            scores[0],
            indices[0]
        ):
            if index == -1:
                continue

            results.append(
                {
                    "chunk": self.chunks[index],
                    "score": float(score),
                }
            )

        return results

    def __len__(self):
        """
        Return the number of stored vectors.
        """

        return self.index.ntotal


if __name__ == "__main__":

    # ---------------------------------------------------------
    # Simple FAISS test
    # ---------------------------------------------------------

    dimension = 384

    store = VectorStore(dimension)

    # Create three fake vectors.
    test_embeddings = np.random.rand(
        3,
        dimension
    ).astype("float32")

    # Normalize them so they behave like real embeddings.
    test_embeddings /= np.linalg.norm(
        test_embeddings,
        axis=1,
        keepdims=True
    )

    test_chunks = [
        "This document explains Large Language Models.",
        "This section discusses Retrieval-Augmented Generation.",
        "This section explains prompt engineering.",
    ]

    store.add(
        test_embeddings,
        test_chunks
    )

    # Use the first vector as a test query.
    results = store.search(
        test_embeddings[0],
        top_k=2
    )

    print(
        f"Vectors stored: {len(store)}"
    )

    print("\nSearch results:")

    for result in results:

        print(
            f"\nScore: "
            f"{result['score']:.4f}"
        )

        print(
            f"Chunk: "
            f"{result['chunk']}"
        )