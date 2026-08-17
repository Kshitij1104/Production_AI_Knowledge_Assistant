from config.paths import DOCUMENTS_DIR, VECTOR_STORE_DIR

from ingestion import IngestionPipeline
from embeddings.vector_store import VectorStore


def main():

    pipeline = IngestionPipeline()

    documents = pipeline.process_directory(
        str(DOCUMENTS_DIR)
    )

    print(
        f"Loaded {len(documents)} chunks."
    )

    if not documents:
        raise RuntimeError(
            "No documents found in data/documents."
        )

    vector_store = VectorStore()

    db = vector_store.create(
        documents
    )

    vector_store.save(
        db,
        VECTOR_STORE_DIR
    )

    print(
        "Vector database created successfully."
    )


if __name__ == "__main__":
    main()