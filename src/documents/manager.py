from pathlib import Path
import hashlib

from src.retriever import Retriever

from .models import Document


class DocumentManager:
    """
    Manages processed NeMoDoc documents.

    Responsibilities:

    - Generate stable document IDs
    - Store document metadata
    - Process PDFs only once
    - Reuse already processed documents
    - Keep document handling independent from chats
    """

    def __init__(
        self,
        storage_directory: str = "data/documents",
    ):
        """
        Initialize the document manager.

        Args:
            storage_directory:
                Directory where document metadata and
                processed document data will eventually live.
        """

        self.storage_directory = Path(
            storage_directory
        )

        self.storage_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.documents: dict[str, Document] = {}

        self.retrievers: dict[str, Retriever] = {}

    # ========================================================
    # DOCUMENT ID
    # ========================================================

    @staticmethod
    def generate_document_id(
        file_bytes: bytes,
    ) -> str:
        """
        Generate a stable document ID from file contents.

        The same PDF produces the same ID even when its
        filename changes.
        """

        return hashlib.sha256(
            file_bytes
        ).hexdigest()

    # ========================================================
    # DOCUMENT PROCESSING
    # ========================================================

    def add_document(
        self,
        file_path: str,
        file_bytes: bytes | None = None,
    ) -> Document:
        """
        Add and process a document.

        If the exact same document was already processed,
        the existing document is returned instead.

        Args:
            file_path:
                Path to the PDF file.

            file_bytes:
                Optional raw PDF bytes.

        Returns:
            Document metadata object.
        """

        path = Path(file_path)

        if not path.exists():

            raise FileNotFoundError(
                f"Document not found: {file_path}"
            )

        # ----------------------------------------------------
        # Read bytes if they were not supplied.
        # ----------------------------------------------------

        if file_bytes is None:

            file_bytes = path.read_bytes()

        # ----------------------------------------------------
        # Generate stable document ID.
        # ----------------------------------------------------

        document_id = (
            self.generate_document_id(
                file_bytes
            )
        )

        # ----------------------------------------------------
        # Reuse already processed document.
        # ----------------------------------------------------

        if document_id in self.documents:

            return self.documents[
                document_id
            ]

        # ----------------------------------------------------
        # Process document.
        # ----------------------------------------------------

        retriever = Retriever()

        document_info = (
            retriever.load_document(
                str(path)
            )
        )

        # ----------------------------------------------------
        # Store retriever in memory.
        #
        # Persistent FAISS storage will be added next.
        # ----------------------------------------------------

        self.retrievers[
            document_id
        ] = retriever

        # ----------------------------------------------------
        # Create document metadata.
        # ----------------------------------------------------

        document = Document(
            document_id=document_id,
            filename=path.name,
            file_hash=document_id,
            storage_path=str(path),
            characters=document_info[
                "characters"
            ],
            chunks=document_info[
                "chunks"
            ],
        )

        self.documents[
            document_id
        ] = document

        return document

    # ========================================================
    # DOCUMENT RETRIEVAL
    # ========================================================

    def get_document(
        self,
        document_id: str,
    ) -> Document | None:
        """
        Return document metadata by ID.
        """

        return self.documents.get(
            document_id
        )

    def get_retriever(
        self,
        document_id: str,
    ) -> Retriever | None:
        """
        Return the retriever associated with a document.
        """

        return self.retrievers.get(
            document_id
        )

    # ========================================================
    # DOCUMENT LIST
    # ========================================================

    def list_documents(self) -> list[Document]:
        """
        Return all managed documents.
        """

        return sorted(
            self.documents.values(),
            key=lambda document: document.updated_at,
            reverse=True,
        )

    # ========================================================
    # DOCUMENT CHECK
    # ========================================================

    def has_document(
        self,
        document_id: str,
    ) -> bool:
        """
        Check whether a document is already managed.
        """

        return document_id in self.documents

    # ========================================================
    # DOCUMENT COUNT
    # ========================================================

    def __len__(self) -> int:
        """
        Return the number of managed documents.
        """

        return len(
            self.documents
        )