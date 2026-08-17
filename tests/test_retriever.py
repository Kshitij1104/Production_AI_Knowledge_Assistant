from embeddings.retriever import Retriever

retriever = Retriever(
    "data/vector_store"
)

documents = retriever.retrieve(
    "What is the leave policy?"
)

for i, doc in enumerate(documents, start=1):

    print("=" * 50)

    print(f"Result {i}")

    print(doc.page_content)

    print(doc.metadata)