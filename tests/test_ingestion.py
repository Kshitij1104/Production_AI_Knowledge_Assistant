from ingestion import IngestionPipeline

pipeline = IngestionPipeline()

documents = pipeline.process_document(
    "knowledge_base/sample_documents/sample.pdf"
)

print(f"Total Chunks: {len(documents)}")

print()

print(documents[0].page_content[:300])

print()

print(documents[0].metadata)