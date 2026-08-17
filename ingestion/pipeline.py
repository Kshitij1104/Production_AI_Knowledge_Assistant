from pathlib import Path

from ingestion.loaders import DocumentLoader
from ingestion.cleaner import TextCleaner
from ingestion.splitter import DocumentSplitter
from ingestion.metadata import MetadataManager


class IngestionPipeline:

    def __init__(self):
        self.loader = DocumentLoader()
        self.splitter = DocumentSplitter()

    def process_document(self, file_path: str):
        """
        Process a single document.
        Returns a list of LangChain Document objects.
        """

        # Step 1 - Load
        documents = self.loader.load(file_path)

        # Step 2 - Clean
        for doc in documents:
            doc.page_content = TextCleaner.clean(doc.page_content)

        # Step 3 - Split
        chunks = self.splitter.split(documents)

        # Step 4 - Metadata
        chunks = MetadataManager.enrich(chunks)

        return chunks

    def process_directory(self, directory: str):
        """
        Process every supported document in a folder.
        """

        all_chunks = []

        directory = Path(directory)

        for file in directory.iterdir():

            if file.suffix.lower() not in [
                ".pdf",
                ".docx",
                ".txt",
                ".md"
            ]:
                continue

            chunks = self.process_document(str(file))

            all_chunks.extend(chunks)

        return all_chunks