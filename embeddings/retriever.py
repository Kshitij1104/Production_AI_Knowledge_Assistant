from config.settings import TOP_K

from embeddings.vector_store import VectorStore


class Retriever:

    def __init__(self, vector_store_path):

        self.vector_store = VectorStore().load(
            vector_store_path
        )

        self.retriever = self.vector_store.as_retriever(
            search_kwargs={
                "k": TOP_K
            }
        )

    def retrieve(self, question: str):

        return self.retriever.invoke(question)