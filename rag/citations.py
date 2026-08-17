from langchain_core.documents import Document


class CitationBuilder:

    @staticmethod
    def build(documents: list[Document]) -> list:

        citations = []

        for doc in documents:

            citations.append(
                {
                    "source": doc.metadata.get("source", "Unknown"),
                    "page": doc.metadata.get("page", "-"),
                }
            )

        return citations