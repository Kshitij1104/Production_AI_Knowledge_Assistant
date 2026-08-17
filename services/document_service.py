from pathlib import Path

from ingestion.pipeline import IngestionPipeline
from embeddings.vector_store import VectorStore


class DocumentService:

    def __init__(self, vector_store_path: str):

        self.vector_store_path = Path(
            vector_store_path
        )

        self.ingestion = IngestionPipeline()
        self.vector_store = VectorStore()


    def index_document(self, file_path: str):

        # -----------------------------------------
        # Step 1: Process document
        # -----------------------------------------

        chunks = self.ingestion.process_document(
            file_path
        )

        if not chunks:
            raise ValueError(
                "No content could be extracted from the document."
            )


        # -----------------------------------------
        # Step 2: Check existing vector database
        # -----------------------------------------

        index_file = (
            self.vector_store_path / "index.faiss"
        )

        if index_file.exists():

            existing_db = self.vector_store.load(
                self.vector_store_path
            )

            # -------------------------------------
            # Add new document chunks
            # -------------------------------------

            existing_db.add_documents(
                chunks
            )

            self.vector_store.save(
                existing_db,
                self.vector_store_path
            )

        else:

            # -------------------------------------
            # Create first vector database
            # -------------------------------------

            vector_db = self.vector_store.create(
                chunks
            )

            self.vector_store.save(
                vector_db,
                self.vector_store_path
            )


        # -----------------------------------------
        # Cleanup temporary uploaded file
        # -----------------------------------------

        file_path = Path(file_path)

        if file_path.exists():

            file_path.unlink()


        return {
            "status": "success",
            "filename": file_path.name,
            "chunks": len(chunks)
        }