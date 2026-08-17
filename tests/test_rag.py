from rag.pipeline import RAGPipeline


pipeline = RAGPipeline()

response = pipeline.ask(
    "What is the leave policy?"
)

print(response.answer)

print(response.citations)

print(response.retrieved_chunks)