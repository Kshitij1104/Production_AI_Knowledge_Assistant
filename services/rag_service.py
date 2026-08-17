from rag.pipeline import RAGPipeline


class RAGService:

    def __init__(
        self,
        vector_store_path,
        llm
    ):

        self.pipeline = RAGPipeline(

            vector_store_path=vector_store_path,

            llm=llm

        )

    def retrieve(self, question):

        return self.pipeline.retrieve(
            question
        )

    def generate(
        self,
        question,
        documents,
        history
    ):

        return self.pipeline.generate(

            question=question,

            documents=documents,

            history=history

        )