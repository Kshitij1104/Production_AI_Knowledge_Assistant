from config.paths import VECTOR_STORE_DIR
from core.llm import LLMFactory
from rag.pipeline import RAGPipeline


def main():

    print("=" * 60)
    print("STEP 17 - RAG GENERATION TEST")
    print("=" * 60)

    # -------------------------------------------------
    # 1. Initialize LLM
    # -------------------------------------------------

    print("\n[1] Initializing LLM...")

    llm = LLMFactory.get_model()

    print("LLM initialized successfully.")

    # -------------------------------------------------
    # 2. Initialize RAG pipeline
    # -------------------------------------------------

    print("\n[2] Initializing RAG pipeline...")

    rag = RAGPipeline(
        vector_store_path=VECTOR_STORE_DIR,
        llm=llm
    )

    print("RAG pipeline initialized successfully.")

    # -------------------------------------------------
    # 3. Ask question
    # -------------------------------------------------

    question = (
        "What technologies are used in the "
        "Production AI Knowledge Assistant?"
    )

    print("\n[3] Question:")
    print(question)

    # -------------------------------------------------
    # 4. Retrieve relevant documents
    # -------------------------------------------------

    print("\n[4] Retrieving documents...")

    documents = rag.retrieve(question)

    print(
        f"Retrieved {len(documents)} document chunks."
    )

    for i, document in enumerate(documents, start=1):

        print("\n" + "-" * 60)
        print(f"Retrieved Document {i}")

        print("\nSource:")
        print(
            document.metadata.get(
                "source",
                "Unknown"
            )
        )

        print("\nContent:")
        print(document.page_content[:500])

    # -------------------------------------------------
    # 5. Generate answer
    # -------------------------------------------------

    print("\n[5] Generating answer with LLM...")

    response = rag.generate(
        question=question,
        documents=documents,
        history=""
    )

    # -------------------------------------------------
    # 6. Display structured response
    # -------------------------------------------------

    print("\n" + "=" * 60)
    print("RAG RESPONSE")
    print("=" * 60)

    print("\nAnswer:")
    print(response.answer)

    print("\nCitations:")

    for citation in response.citations:
        print(f"- {citation}")

    print("\nConfidence:")
    print(response.confidence)

    print("\n" + "=" * 60)
    print("STEP 17 TEST COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()