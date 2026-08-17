from embeddings.retriever import Retriever

from rag.formatter import ContextFormatter
from rag.generator import Generator


class RAGPipeline:

    def __init__(
        self,
        vector_store_path,
        llm
    ):

        self.retriever = Retriever(
            vector_store_path
        )

        self.formatter = ContextFormatter()

        self.generator = Generator(llm)

    def retrieve(self, question: str):

        return self.retriever.retrieve(
            question
        )

    def generate(
        self,
        question: str,
        documents,
        history: str
    ):

        context = self.formatter.format(
            documents
        )

        citations = []

        for document in documents:

            source = document.metadata.get(
                "source"
            )

            if source and source not in citations:
                citations.append(source)

        return self.generator.generate(

            question=question,

            context=context,

            history=history,

            citations=citations

        )