import uuid


class MetadataManager:

    @staticmethod
    def enrich(documents):

        enriched = []

        for index, doc in enumerate(documents):

            metadata = dict(doc.metadata)

            metadata["chunk_id"] = str(uuid.uuid4())

            metadata["chunk_number"] = index + 1

            metadata["source"] = metadata.get("source", "Unknown")

            doc.metadata = metadata

            enriched.append(doc)

        return enriched